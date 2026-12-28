# Wide-angle lens, 4 elements, 1.11 mm, f/2.04

- lens: US11125976B2/embodiment-7
- source: US11125976B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 2.04
- half_field_deg: 62.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system comprising
four lenses of −−+−, +−+−, +++− or −++− refractive powers, image capturing unit and electronic
device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.11 mm at f/2.04, with a
half field of 62.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.386 | 0.287 | 1.545 / 56.1 | element 1, asphere |
| 2 | -2.686 | 0.308 | air | asphere |
| 3 | infinity | 0.079 | air | stop |
| 4 | -4.619 | 0.365 | 1.544 / 56 | element 2, asphere |
| 5 | -0.925 | 0.04 | air | asphere |
| 6 | infinity | 0.04 | air |  |
| 7 | -12.95 | 0.65 | 1.534 / 55.9 | element 3, asphere |
| 8 | -0.534 | 0.03 | air | asphere |
| 9 | 1.878 | 0.284 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.55 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.231 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.507 | 4.4099E-01 | -3.1124E-01 | -8.8373E-01 | 3.1487E+00 | -4.0555E+00 | 2.4307E+00 | -5.6064E-01 |
| 2 | -16.397 | 2.2466E+00 | -8.6774E+00 | 1.5787E+01 | 3.7873E+01 | -2.3943E+02 | 4.262E+02 | -2.6385E+02 |
| 4 | -45.872 | -1.8016E-03 | -3.5757E+01 | 5.6097E+02 | -4.8558E+03 | 1.5325E+04 | 0 | 0 |
| 5 | -1.7973 | 2.3442E+00 | -6.5438E+01 | 8.1145E+02 | -6.3086E+03 | 2.8631E+04 | -6.9957E+04 | 7.0929E+04 |
| 7 | 82.356 | 2.0545E+00 | -1.8325E+01 | 1.0429E+02 | -3.841E+02 | 8.6915E+02 | -1.0628E+03 | 5.3561E+02 |
| 8 | -3.445 | 7.1402E-01 | -1.0896E+01 | 5.0482E+01 | -1.4386E+02 | 2.7076E+02 | -3.18E+02 | 1.853E+02 |
| 9 | -15.788 | 5.3584E-01 | -1.4394E+01 | 5.8257E+01 | -1.5572E+02 | 2.4786E+02 | -1.8934E+02 | 4.8153E+01 |
| 10 | -2.4954 | -1.2548E+00 | 1.4633E+00 | -4.3823E-01 | -2.0148E+00 | 3.3742E+00 | -2.1172E+00 | 4.8148E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.05 | mm | 0.0164 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.03 | mm | 0.00824 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.29 | mm | 0.0103 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
