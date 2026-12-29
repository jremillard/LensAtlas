# Wide-angle lens, 11 elements, 18.5 mm, f/2.9

- lens: US6687061B2/embodiment-6
- source: US6687061B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 2.9
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Corporation from the patent "Wide-angle lens system". It has 11 elements
and 2 aspheric surfaces. The focal length is 18.5 mm at f/2.9, with a half field of 50.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.551 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.358 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 16.575 | 2.498 | air |  |
| 3 | 20.292 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 15.398 | 5.277 | air |  |
| 5 | 29.47 | 2.384 | 1.68667 / 31.2 | element 3 |
| 6 | 43.823 | 0.2 | air |  |
| 7 | 25.523 | 1.3 | 1.8 / 53 | element 4 |
| 8 | 10.5 | 14.478 | air | asphere |
| 9 | 39.795 | 4.2 | 1.62664 / 35.6 | element 5 |
| 10 | -23.221 | 0.275 | air |  |
| 11 | -22.338 | 1.5 | 1.804 / 46.6 | element 6 |
| 12 | 285.421 | 0.2 | air |  |
| 13 | 28.612 | 5 | 1.5374 / 47.7 | element 7 |
| 14 | -32.06 | 2.601 | air |  |
| 15 | 45.079 | 6.994 | 1.48749 / 70.2 | element 8 |
| 16 | -17.17 | 1.4 | 1.84666 / 23.8 | element 9 |
| 17 | -42.431 | 6.498 | air |  |
| 18 | -282.43 | 1.3 | 1.834 / 37.2 | element 10 |
| 19 | 20.078 | 0.105 | air |  |
| 20 | 21.156 | 4.137 | 1.58636 / 60.9 | element 11 |
| 21 | -27.341 | 36.397977 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 3.758E-05 | -3.151E-08 | -2.401E-10 | -6.69E-12 |
| 21 | 0 | 3.102E-05 | 1.164E-07 | 1.161E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.4 | mm | 0.146 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- Stop: the patent prints it as 1.05 in front of surface 15.
