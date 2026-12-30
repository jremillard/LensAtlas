# Zoom lens, 11 elements, 39.14 to 184.96 mm, f/3.88 to 11.03

- lens: US5946145A/embodiment-3
- source: US5946145A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.14 to 184.96
- f_number: 3.88 to 11.03
- half_field_deg: 28.92 to 6.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and one aspheric surface. The focal length is 39.14 to 184.96 mm at f/3.88 to 11.03, with a
half field of 28.92 to 6.54 degrees. The table gives 4 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.14 | 3.88 | 28.93 | 1.52 | 3.1879 | 4.4121 | 19.4714 | 7.977869 |
| 2 | 76 | 6.18 | 15.36 | 13.6352 | 4.4593 | 3.1407 | 11.429 | 29.077368 |
| 3 | 126.67 | 8.71 | 9.44 | 22.0308 | 5.5276 | 2.0724 | 6.9182 | 53.542454 |
| 4 | 184.96 | 11.03 | 6.54 | 28.3806 | 6.3333 | 1.2667 | 3.9639 | 77.696217 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.1339 | 4.307 | 1.48749 / 70.45 | element 1 |
| 2 | -41.1481 | 1.393 | 1.84666 / 23.83 | element 2 |
| 3 | -68.2191 | d3 | air |  |
| 4 | -47.9179 | 1.013 | 1.835 / 42.97 | element 3 |
| 5 | 21.56 | 0.887 | air |  |
| 6 | 19.7334 | 3.42 | 1.76182 / 26.55 | element 4 |
| 7 | -74.3293 | d7 | air |  |
| 8 | -21.2735 | 1.013 | 1.6516 / 58.44 | element 5 |
| 9 | 190.949 | d9 | air |  |
| 10 | infinity | 1.773 | air | stop |
| 11 | 37.1797 | 3.8 | 1.48749 / 70.45 | element 6 |
| 12 | -14.3026 | 1.013 | 1.84666 / 23.83 | element 7 |
| 13 | -25.2207 | 0.633 | air |  |
| 14 | 59.8053 | 2.533 | 1.5145 / 63.05 | element 8 |
| 15 | -25.4068 | d15 | air | asphere |
| 16 | -128.2557 | 3.42 | 1.7552 / 27.53 | element 9 |
| 17 | -27.1041 | 0.613 | air |  |
| 18 | -55.9699 | 1.267 | 1.8042 / 46.51 | element 10 |
| 19 | 126.6667 | 6.623 | air |  |
| 20 | -15.1206 | 1.52 | 1.8042 / 46.51 | element 11 |
| 21 | -67.9965 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 2.4652E-05 | 6.3844E-08 | -5.8082E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9845 | mm | 0.0319 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 76 | mm | 0.304 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.0855 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 126.67 | mm | 0.507 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.5611 | mm | 0.214 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 184.96 | mm | 0.74 | printed | lens table of Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 77.73 | mm | 0.311 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: A6 is printed with a minus sign, -6.38440E-08. With it the light on the axis does not
  come to a sharp focus at any position (rms radius 0.055 to 0.17), with a plus sign it does (0.003
  to 0.007). Embodiment 4, nearly the same lens, has a plus sign there.
- Half field: the patent prints "2 omega = 28.92 to 6.54", but these are half angles, as in embodiments
  2 and 4: they give the half diagonal of 35 mm film at all positions.
