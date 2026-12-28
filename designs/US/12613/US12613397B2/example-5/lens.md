# Camera lens, 14 elements, 56.57 mm, f/1.75

- lens: US12613397B2/example-5
- source: US12613397B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.57
- f_number: 1.75
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 56.57 mm at f/1.75, with a half field of
26.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 619.6962 | 1.7 | 1.51742 / 52.15 | element 1 |
| 2 | 53.001 | 6.4799 | air |  |
| 3 | 63.699 | 3.0525 | 1.8485 / 43.79 | element 2 |
| 4 | 97.7288 | 13.68 | air |  |
| 5 | 47.2761 | 4.3853 | 2.00069 / 25.46 | element 3 |
| 6 | 207.9748 | 0.4957 | air |  |
| 7 | 45.5476 | 4.8536 | 1.55032 / 75.5 | element 4 |
| 8 | 1358.1542 | 1.3 | 1.80518 / 25.46 | element 5 |
| 9 | 42.3094 | 5.1951 | air |  |
| 10 | infinity | 7.9175 | air | stop |
| 11 | -65.6244 | 3.0342 | 1.67686 / 54.8 | element 6, asphere |
| 12 | -34.3731 | 0.7793 | air | asphere |
| 13 | -37.2705 | 1.3 | 1.5927 / 35.45 | element 7 |
| 14 | 20.8727 | 12.336 | 1.55032 / 75.5 | element 8 |
| 15 | -24.2821 | 0.6247 | air |  |
| 16 | -23.4861 | 1.22 | 1.77047 / 29.74 | element 9 |
| 17 | 47.3162 | 7.4334 | 1.902 / 25.26 | element 10 |
| 18 | -36.8872 | 1.83 | air |  |
| 19 | 64.3302 | 8.4883 | 1.8707 / 40.73 | element 11 |
| 20 | -49.9352 | 1.42 | 1.5927 / 35.45 | element 12 |
| 21 | 43.2942 | 5.8023 | air |  |
| 22 | -91.9029 | 1.3 | 1.48749 / 70.44 | element 13 |
| 23 | -1098.1976 | 4.1309 | air |  |
| 24 | -156.0822 | 2.858 | 1.68948 / 31.02 | element 14, asphere |
| 25 | infinity | 17.4417 | air | asphere |
| 26 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.0907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -1.4684544E-05 | 1.4193437E-08 | -9.9616058E-10 | 1.8421719E-11 | -2.19339E-13 | 1.6266855E-15 | -7.3958895E-18 |
| 12 | 0 | -6.8380996E-06 | 1.4704274E-08 | -7.9138466E-10 | 1.3306035E-11 | -1.4369797E-13 | 9.6817276E-16 | -4.0354185E-18 |
| 24 | 0 | -3.9688167E-05 | 1.0499302E-07 | -7.891738E-10 | 4.8224519E-12 | -1.8169691E-14 | 3.9210226E-17 | -3.7131076E-20 |
| 25 | 0 | -3.4632069E-05 | 8.6720325E-08 | -3.97372E-10 | 1.4871086E-12 | -1.5553129E-15 | -1.024821E-17 | 4.593719E-20 |

| surface | A18 | A20 |
|---|---|---|
| 11 | 1.8774417E-20 | -2.0582374E-23 |
| 12 | 9.4770742E-21 | -9.7205315E-24 |
| 24 | -6.6484212E-24 | 2.6860442E-26 |
| 25 | -7.5481412E-23 | 4.5910618E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.57 | mm | 0.226 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from surface 25, plane plates counted as thickness / index |  | 20.64 | mm | 0.0826 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, surface of
  the back focus.
