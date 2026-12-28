# Camera lens, 8 elements, 23.733 mm, f/2.06

- lens: US11209662B2/example-3
- source: US11209662B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.733
- f_number: 2.06
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 6 aspheric surfaces. The focal length is 23.733 mm at f/2.06, with a half field of 31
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
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.06454 | 0.9 | 1.51742 / 52.43 | element 1 |
| 2 | 26.94734 | 6.94 | air |  |
| 3 | 14.44034 | 2.64 | 1.72916 / 54.68 | element 2 |
| 4 | 59.00052 | 0.8 | air |  |
| 5 | infinity | 6.17 | air | stop |
| 6 | -13.89352 | 1.98 | 1.92286 / 18.9 | element 3 |
| 7 | 249.99496 | 0.16 | air |  |
| 8 | 579.52958 | 3.41 | 2.001 / 29.13 | element 4 |
| 9 | -15.7864 | 0.2 | air |  |
| 10 | 19.95846 | 3.53 | 1.7725 / 49.46 | element 5, asphere |
| 11 | 44.67426 | 2.87 | air | asphere |
| 12 | -9.01492 | 2.42 | 1.7725 / 49.46 | element 6, asphere |
| 13 | -6.90131 | 2.12 | air | asphere |
| 14 | -10.93619 | 1.1 | 1.8061 / 40.73 | element 7, asphere |
| 15 | -641.79209 | 0.5 | air | asphere |
| 16 | 100.3941 | 1.97 | 2.001 / 29.13 | element 8 |
| 17 | infinity | 2.3 | air |  |
| 18 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 2.278375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | 9.3510881E-05 | -2.1688433E-04 | 1.3814513E-04 | -4.494163E-05 | 5.0813026E-06 | 1.1793243E-06 | -5.2477076E-07 |
| 11 | -1 | 5.3711507E-04 | -4.284227E-04 | 1.4237459E-04 | 4.0372016E-06 | -1.1890304E-05 | 1.615598E-06 | 3.6143765E-07 |
| 12 | -1 | 7.5281976E-04 | -7.8473817E-05 | 3.3319016E-05 | 1.000814E-04 | -1.8297029E-05 | -3.5982063E-06 | 1.1215332E-06 |
| 13 | -1 | -1.7063725E-04 | 1.510882E-03 | -2.1228687E-04 | 5.0360799E-05 | 6.549259E-06 | -5.5082588E-06 | 3.2035554E-07 |
| 14 | -0.1 | -4.5764055E-04 | 2.5349038E-03 | 3.4567381E-04 | -1.6846237E-04 | -2.661599E-05 | 8.1342148E-06 | 1.0154495E-06 |
| 15 | -0.1 | -1.3746659E-03 | 1.977811E-03 | 1.1675563E-04 | -1.6454527E-04 | 2.3084057E-06 | 6.1812361E-06 | -3.4676643E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 5.2146787E-08 | 9.1991168E-09 | -2.5773443E-09 | 7.4178779E-11 | 3.8123044E-11 | -3.8657079E-12 | -1.6649432E-13 |
| 11 | -1.0656005E-07 | -9.3570945E-10 | 2.8375138E-09 | -1.9166019E-10 | -3.4455027E-11 | 4.3848055E-12 | 1.3860466E-13 |
| 12 | 2.3963244E-08 | -3.0027977E-08 | 1.1938263E-09 | 4.2211798E-10 | -3.0857993E-11 | -3.1701611E-12 | 3.1210346E-13 |
| 13 | 1.9156939E-07 | -2.3326861E-08 | -3.149108E-09 | 5.7306902E-10 | 2.2294805E-11 | -7.1940369E-12 | 4.1449088E-14 |
| 14 | -2.6317819E-07 | -2.2667307E-08 | 5.5421729E-09 | 3.0712242E-10 | -7.4179073E-11 | -2.5722617E-12 | 6.1870346E-13 |
| 15 | -1.2771584E-07 | 1.1152923E-08 | 1.479808E-09 | -1.779776E-10 | -8.6214955E-12 | 1.565637E-12 | 9.7340667E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | 4.0494607E-14 | -7.8859478E-16 | -1.4101266E-16 | 6.4702177E-18 |
| 11 | -3.9595839E-14 | 6.9738295E-16 | 1.3039696E-16 | -5.4922505E-18 |
| 12 | 1.1452799E-14 | -1.4504417E-15 | -1.3848427E-17 | 2.4913455E-18 |
| 13 | 4.4016733E-14 | -1.2708904E-15 | -1.0957625E-16 | 4.7782406E-18 |
| 14 | 1.1796559E-14 | -2.8903593E-15 | -2.4121127E-17 | 5.8950021E-18 |
| 15 | -7.2412889E-15 | 1.3389623E-16 | 1.3850913E-17 | -4.7912373E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.733 | mm | 0.0949 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from surface 17, plane plates counted as thickness / index |  | 5.435 | mm | 0.0217 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.0 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, surface
  of the back focus.
- The printed Bf is measured in air from the flat rear face of the last lens (surface 17).
