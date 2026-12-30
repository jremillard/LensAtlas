# Zoom lens, 15 elements, 28.8 to 194 mm, f/3.58 to 5.8

- lens: US6556356B2/example-1
- source: US6556356B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 3.58 to 5.8
- half_field_deg: 38.085 to 6.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and 2
aspheric surfaces. The focal length is 28.8 to 194 mm at f/3.58 to 5.8, with a half field of 38.085
to 6.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d23 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.58 | 38.085 | 2.0586 | 22.248 | 7.7369 | 40.887045 |
| 2 | 77.04 | 5.02 | 15.25 | 22.0892 | 11.0145 | 4.4472 | 66.282946 |
| 3 | 194 | 5.8 | 6.18 | 40.246 | 2.047 | 3.292 | 79.344928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.5168 / 64.2 |  |
| 2 | infinity | 3.87 | air |  |
| 3 | 101.3524 | 2 | 1.84666 / 23.83 | element 1 |
| 4 | 55.1234 | 7.95 | 1.603 / 65.47 | element 2 |
| 5 | 514.0711 | 0.15 | air |  |
| 6 | 53.8816 | 5.55 | 1.713 / 53.85 | element 3 |
| 7 | 188.8507 | d7 | air |  |
| 8 | 179.2215 | 0.12 | 1.5202 / 52.02 | element 4, asphere |
| 9 | 96.46 | 1 | 1.8042 / 46.51 | element 5 |
| 10 | 16.1199 | 6.9 | air |  |
| 11 | -39.5311 | 0.9 | 1.788 / 47.38 | element 6 |
| 12 | 66.0766 | 0.2 | air |  |
| 13 | 36.022 | 4.35 | 1.84666 / 23.78 | element 7 |
| 14 | -42.4032 | 1.3 | air |  |
| 15 | -24.4705 | 0.9 | 1.755 / 52.32 | element 8 |
| 16 | -265.9233 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 32.3451 | 2.85 | 1.62299 / 58.17 | element 9 |
| 19 | -274.7066 | 0.1 | air |  |
| 20 | 26.3218 | 4.75 | 1.497 / 81.61 | element 10 |
| 21 | -34.1071 | 0.4 | air |  |
| 22 | -29.4561 | 0.9 | 1.834 / 37.17 | element 11 |
| 23 | 100 | d23 | air |  |
| 24 | 41.6895 | 4.1 | 1.56384 / 60.69 | element 12, asphere |
| 25 | -30.6077 | 2.35 | air |  |
| 26 | 44.5284 | 2 | 1.76182 / 26.52 | element 13 |
| 27 | 24.4366 | 3.15 | air |  |
| 28 | 42887.624 | 6.05 | 1.59551 / 39.23 | element 14 |
| 29 | -12.0534 | 1.1 | 1.83481 / 42.72 | element 15 |
| 30 | -60.8453 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 2.8712 | 8.6815E-06 | -9.5216E-09 | 1.9337E-12 | 9.5983E-14 |
| 24 | -2.4917 | -1.3756E-05 | 2.3631E-08 | 2.8851E-11 | 5.3872E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 77.04 | mm | 0.308 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.8865 | mm | 0.164 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 66.282 | mm | 0.265 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.3436 | mm | 0.317 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
