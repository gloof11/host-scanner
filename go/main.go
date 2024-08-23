// Take an IP address or subnet as an input [*]
// Make a list of each IP address [*]
// Ping each IP address
// Display if each IP address is alive or down

package main

import (
	"fmt"
	"os/exec"

	"github.com/seancfoley/ipaddress-go/ipaddr"
)

func main(){
  var strInputAddress string
  fmt.Println("Please enter an IP address in the form of a CIDR address (e.g. 192.168.1.0/24 or 192.168.1.1/32)")
  fmt.Scan(&strInputAddress)

  subnet := ipaddr.NewIPAddressString(strInputAddress).GetAddress().WithoutPrefixLen()
  iterator := subnet.Iterator()

  for next := iterator.Next(); next != nil; next = iterator.Next() {
    currentIPAdress := fmt.Sprintf("%s", next)

    output, err := exec.Command("ping", "-c", "1", currentIPAdress).Output()
    if err != nil {
      fmt.Println(err)
    } 
    fmt.Println(string(output))
  }
}
