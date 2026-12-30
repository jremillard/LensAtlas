# Zoom lens, 15 elements, 17.51 to 82.4502 mm, f/3.60511 to 5.76808

- lens: US8934177B2/embodiment-2
- source: US8934177B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 82.4502
- f_number: 3.60511 to 5.76808
- half_field_deg: 34.9558 to 7.1453
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 15 elements and 5 aspheric surfaces. The
focal length is 17.51 to 82.4502 mm at f/3.60511 to 5.76808, with a half field of 34.96 to 7.145
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d19 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.51 | 3.60511 | 34.9558 | 1.0018 | 26.5949 | 1.6315 | 3.1 | 16.6064 | 14.949377 |
| 2 | 37.9714 | 4.94437 | 15.4331 | 14.8023 | 11.5591 | 2.8668 | 7.8056 | 11.9008 | 14.949319 |
| 3 | 82.4502 | 5.76808 | 7.1453 | 26.6821 | 1 | 1.546 | 11.9949 | 7.7121 | 14.948041 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.1155 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.1707 | 8.5357 | 1.72916 / 54.7 | element 2 |
| 3 | -411.9202 | 0.153 | 1.5134 / 52.9 | element 3 |
| 4 | -262.5207 | d4 | air | asphere |
| 5 | -228.3628 | 0.95 | 1.91082 / 35.2 | element 4 |
| 6 | 13.0101 | 3.8447 | air |  |
| 7 | -34.2734 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 30.4035 | 0.15 | air |  |
| 9 | 22.1151 | 2.4321 | 1.94595 / 18 | element 6 |
| 10 | 236.7969 | d10 | air |  |
| 11 | 13.572 | 3.0347 | 1.68893 / 31.2 | element 7 |
| 12 | 113.012 | 0.15 | air |  |
| 13 | 36.6491 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 10.8668 | 3.1192 | 1.5067 / 70.5 | element 9 |
| 15 | 847.0888 | d15 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 35.484 | 3.3315 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.063 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | -17.9442 | d19 | air |  |
| 20 | 32.6858 | 0.6 | 1.91082 / 35.2 | element 12 |
| 21 | 12.8301 | 2.612 | air |  |
| 22 | -9.6004 | 0.5 | 1.7725 / 49.6 | element 13 |
| 23 | -78.4058 | 3.3398 | 1.7495 / 35 | element 14 |
| 24 | -11.244 | d24 | air |  |
| 25 | 22.207 | 4.3624 | 1.5067 / 70.5 | element 15 |
| 26 | 130.9673 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.99370E-06 | -8.81281E-10 | 0 | 0 |
| 7 | 0 | 8.32910E-06 | -1.83944E-07 | 3.18843E-09 | -2.47872E-11 |
| 15 | 0 | 9.53487E-05 | -1.73705E-08 | 7.95402E-09 | -1.09002E-10 |
| 17 | 0 | -2.69939E-06 | -7.00806E-08 | 2.96797E-10 | -2.76709E-12 |
| 26 | 0 | 8.41206E-06 | -6.10967E-08 | -3.49600E-11 | 5.55153E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.51 | mm | 0.07 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 37.9714 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 82.4502 | mm | 0.33 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.9558 deg, position 1 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | 15.4331 deg, position 2 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| ih_3 | image height of the chief ray, magnitude | 7.1453 deg, position 3 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
