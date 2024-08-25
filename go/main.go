package main

import (
	"flag"
	"fmt"
	"os"
	"os/exec"
	"regexp"
	"sync"

	"github.com/seancfoley/ipaddress-go/ipaddr"
)

var (
  boolLive bool
)

func pingHosts(ip string) (host string, alive bool){
    currentIPAdress := fmt.Sprintf("%s", ip)

    _, err := exec.Command("ping", "-c", "1", currentIPAdress).Output()
    if err != nil {
      if boolLive {
        fmt.Printf("%s is down!\n", ip)
      }
      return ip, false
    } else {
      if boolLive {
        fmt.Printf("%s is up!\n", ip) 
      }
      return ip, true
    }

}

func main() {
  flag.BoolVar(&boolLive, "live", false, "Show a live output of pings")
  flag.Parse()

  cidrRegex, _ := regexp.Compile(`^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])/(3[0-2]|[12]?[0-9])$`)

  var strInputAddress string
  fmt.Println("Please enter an IP address in the form of a CIDR address (e.g. 192.168.1.0/24 or 192.168.1.1/32)")
  fmt.Scan(&strInputAddress)

  if !cidrRegex.MatchString(strInputAddress) {
    fmt.Println("Invalid IP address format. Please enter an IP address in the form of a CIDR address (e.g. 192.168.1.0/24 or 192.168.1.1/32)")
    os.Exit(2)
  }

  subnet := ipaddr.NewIPAddressString(strInputAddress).GetAddress().WithoutPrefixLen()
  iterator := subnet.Iterator()
  var activeHosts[] string

  fmt.Println("Currently scanning all networks in", strInputAddress, "subnet. Please wait.")

  var wg sync.WaitGroup

  for ip := iterator.Next(); ip != nil; ip = iterator.Next() {
    wg.Add(1)
    currentIPAddress := fmt.Sprintf("%s", ip)
    go func() {
      hostIP, hostCheck := pingHosts(currentIPAddress)
      if hostCheck == true {
        activeHosts = append(activeHosts, hostIP)
      }
      wg.Done()
    }()
  }

  wg.Wait()

  if !boolLive {
    for _, host := range activeHosts {
      fmt.Println(host, "is up!")
    }
  }

  fmt.Println("Done!")
}
