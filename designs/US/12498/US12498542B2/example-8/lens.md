# Wide-angle lens, 11 elements, 10.36 mm, f/2.81

- lens: US12498542B2/example-8
- source: US12498542B2
- example: Example 8, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.36
- f_number: 2.81
- half_field_deg: 88.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 6 aspheric surfaces. The focal length is 10.36 mm at f/2.81, with a half field
of 88.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 88.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.2374 | 1.1554 | 1.57135 / 52.95 | element 1 |
| 2 | 16.7655 | 1 | air |  |
| 3 | -596.4827 | 1.0429 | 1.62263 / 58.16 | element 2, asphere |
| 4 | 18.4514 | 0.7345 | air | asphere |
| 5 | 11.7081 | 0.8 | 1.43875 / 94.66 | element 3 |
| 6 | 6.8564 | 3.3317 | air |  |
| 7 | 38.2901 | 1.0537 | 1.68948 / 31.02 | element 4, asphere |
| 8 | 16.4409 | 0.1926 | air | asphere |
| 9 | 15.4092 | 4.0178 | 1.95906 / 17.47 | element 5 |
| 10 | 18.6792 | 4.4237 | 1.43875 / 94.94 | element 6 |
| 11 | -10.163 | 0.2003 | air |  |
| 12 | infinity | 0.6002 | air | stop |
| 13 | 13.1404 | 3.2775 | 1.95906 / 17.47 | element 7 |
| 14 | 8.4586 | 1.5826 | 1.95375 / 32.32 | element 8 |
| 15 | 13.6351 | 0.7782 | air |  |
| 16 | -82.1447 | 1.9938 | 1.72903 / 54.04 | element 9, asphere |
| 17 | -9.6097 | 0.4213 | air | asphere |
| 18 | -8.8184 | 0.9159 | 1.59551 / 39.24 | element 10 |
| 19 | 23.6165 | 3.6822 | 1.72916 / 54.68 | element 11 |
| 20 | -15.3592 | 13.3555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 760.07354 | 1.2133737E-03 | 2.1186708E-04 | 4.9729745E-04 | -1.6371966E-04 | 1.7414233E-05 | -4.03544E-07 | -1.4666357E-08 |
| 4 | 0.644124 | 1.0768179E-03 | 1.2670598E-03 | -4.8643401E-04 | 3.9520932E-04 | -1.4344566E-04 | 2.3402243E-05 | -1.5605333E-06 |
| 7 | 5.3037097 | -5.1383243E-05 | -1.5477494E-04 | -1.0621058E-04 | 2.6028662E-05 | -1.9387719E-06 | -6.0458587E-07 | 1.3444776E-08 |
| 8 | -3.1154684 | -1.8206538E-04 | 1.0837081E-04 | -3.6624396E-04 | 1.6342415E-04 | -2.8078966E-05 | -3.0627888E-06 | 1.5839454E-06 |
| 16 | 7.8973907 | -5.8042249E-04 | 7.5379702E-04 | -2.9356417E-04 | 1.0525572E-04 | -1.6776585E-05 | -5.2380406E-07 | 6.2829075E-07 |
| 17 | 0.3209933 | 3.7158491E-04 | 7.6248128E-06 | 2.3038464E-04 | -1.1081637E-04 | 3.8775189E-05 | -5.8404147E-06 | -9.5231242E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.5052291E-09 | 4.2301926E-10 | -2.4761754E-11 | 9.6213203E-12 | -1.3338187E-12 | 7.2097208E-14 | -1.3674987E-15 |
| 4 | -2.3170489E-08 | 1.3347199E-08 | -2.3075893E-09 | 3.4252002E-10 | -3.1817175E-11 | 1.4854935E-12 | -9.9886728E-15 |
| 7 | 2.450483E-08 | -2.4285996E-09 | 2.329349E-09 | -8.751547E-10 | 1.3036561E-10 | -1.0116043E-11 | 3.8247607E-13 |
| 8 | -4.8368112E-08 | -3.7441908E-08 | 4.6830645E-09 | -6.7473424E-11 | -9.4399356E-12 | -2.1293784E-12 | 2.7611921E-13 |
| 16 | 1.5215079E-08 | -9.6467492E-09 | -5.5909715E-09 | 1.5081937E-09 | -1.1188783E-10 | 1.6125966E-11 | -2.5603166E-12 |
| 17 | 1.0983491E-07 | -9.8137269E-10 | -6.7639654E-10 | -3.1729094E-10 | 7.9119955E-11 | -1.9163445E-12 | -3.4295439E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.36 | mm | 0.0414 | printed | TABLE-US-00029 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.36 | mm | 0.0534 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
