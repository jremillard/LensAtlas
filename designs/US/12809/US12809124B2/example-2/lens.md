# Zoom lens, 7 elements, 11.2 to 27.499 mm, f/3.27 to 3.9

- lens: US12809124B2/example-2
- source: US12809124B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.2 to 27.499
- f_number: 3.27 to 3.9
- half_field_deg: 6.86 to 2.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It has
7 elements and one aspheric surface. The focal length is 11.2 to 27.499 mm at f/3.27 to 3.9, with a
half field of 6.86 to 2.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 11.2 | 3.273 | 6.8625 | 1.5949 | 7.1424 | 6.01695 | 5.16455 |
| 2 | 16.7992 | 3.5 | 4.4 | 4.8161 | 3.9212 | 4.17129 | 7.01043 |
| 3 | 27.4993 | 3.905 | 2.643 | 8.0373 | 0.7 | 1.87675 | 9.3048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.533 | 1.2 | 1.6779 / 54.9 | element 1 |
| 2 | infinity | 2.8 | 1.5168 / 64.21 |  |
| 3 | infinity | 2.8 | 1.5168 / 64.21 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 11.97 | 0.5 | 1.94594 / 17.98 | element 2 |
| 6 | 7.817 | d6 | air |  |
| 7 | -8.699 | 0.5 | 1.6779 / 54.9 | element 3 |
| 8 | 6.437 | 0.1 | air |  |
| 9 | 6.818 | 0.8 | 1.94594 / 17.98 | element 4 |
| 10 | 11.409 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.276 | 1.1 | 1.6779 / 54.9 | element 5, asphere |
| 13 | -31.912 | 0.1 | air |  |
| 14 | 6.684 | 0.4 | 1.94594 / 17.98 | element 6 |
| 15 | 4.442 | d15 | air |  |
| 16 | 4.593 | 3.271 | 1.5312 / 56.51 | element 7 |
| 17 | 5.961 | d17 | air |  |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.34792 | -3.390915E-04 | -2.210576E-05 | -1.690132E-06 | 9.416985E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16.7992 | mm | 0.0672 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 27.4993 | mm | 0.11 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
