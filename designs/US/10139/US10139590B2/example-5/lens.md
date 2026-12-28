# Camera lens, 6 elements, 6.531 mm, f/1.6

- lens: US10139590B2/example-5
- source: US10139590B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.531
- f_number: 1.6
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 6.531 mm at f/1.6, with a half field of 38.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.58259 | 1.044 | 1.58913 / 61.13 | element 1 |
| 2 | 5.34072 | 1.614 | air |  |
| 3 | 18.64849 | 2.636 | 1.755 / 52.32 | element 2 |
| 4 | -131.13431 | 2.108 | air |  |
| 5 | infinity | 0.193 | air | stop |
| 6 | 9.77581 | 3.689 | 1.755 / 52.32 | element 3 |
| 7 | -12.51082 | 0.22 | air |  |
| 8 | 10.63266 | 0.857 | 1.6335 / 23.62 | element 4, asphere |
| 9 | 4.85942 | 0.227 | air | asphere |
| 10 | 5.98876 | 4.276 | 1.53114 / 55.43 | element 5, asphere |
| 11 | -7.42135 | 0.675 | air | asphere |
| 12 | -6.95358 | 2.189 | 1.6335 / 23.62 | element 6, asphere |
| 13 | 184.22198 | 0.5 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -4.0483259 | 2.5227811E-18 | -2.7312921E-03 | -3.8006373E-04 | 3.5728748E-04 | -1.0320016E-04 | -2.7861004E-05 | 3.0859328E-05 |
| 9 | -0.18653475 | -5.2902413E-17 | -1.146344E-03 | 5.7271889E-04 | -9.1918814E-04 | 3.2537773E-04 | 8.6846987E-05 | -1.2195175E-04 |
| 10 | 0.2315539 | 2.5416577E-17 | 3.9017128E-03 | 9.0350016E-05 | -7.734551E-04 | 3.8195189E-04 | -2.6134373E-05 | -7.0312697E-05 |
| 11 | -0.77866246 | 4.8297133E-17 | 4.6815446E-03 | 3.0059019E-03 | -1.9325463E-03 | -1.824295E-04 | 3.5303533E-04 | -1.528023E-05 |
| 12 | -5.7188471 | 1.2897117E-18 | 2.7637688E-03 | 5.233527E-03 | -3.9876551E-03 | -2.1688467E-05 | 7.089027E-04 | -1.4926017E-04 |
| 13 | -1.43373647 | 2.1696298E-16 | 1.7570127E-03 | 2.4275719E-03 | -1.1250364E-03 | -9.4730277E-05 | -4.753804E-05 | 1.2166435E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -6.4324125E-06 | -3.782121E-07 | 2.7251806E-07 | -2.4963264E-08 | -3.3485143E-09 | 1.0036278E-09 | -6.641948E-11 |
| 9 | 2.6401541E-05 | 6.0229914E-06 | -2.0815075E-06 | -2.22573E-07 | 8.6041333E-08 | 2.5664127E-09 | -1.2365101E-09 |
| 10 | 2.0700172E-05 | 3.0213406E-06 | -1.3765208E-06 | -9.3798119E-08 | 4.8981765E-08 | 8.813243E-10 | -6.4337325E-10 |
| 11 | -3.5053044E-05 | 1.0524338E-06 | 2.6965101E-06 | -9.081777E-08 | -9.5996182E-08 | 1.6160156E-09 | 1.3624089E-09 |
| 12 | -5.0248865E-05 | 1.8748831E-05 | 7.8709283E-07 | -8.8259189E-07 | 5.537717E-08 | 1.4711884E-08 | -1.7506507E-09 |
| 13 | -3.371004E-05 | -1.5363466E-06 | 1.1068861E-06 | 1.2292234E-07 | -3.9447209E-08 | -1.6287528E-09 | 4.7154607E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.531 | mm | 0.0261 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.717 | mm | 0.0149 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
