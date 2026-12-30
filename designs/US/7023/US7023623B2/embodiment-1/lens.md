# Zoom lens, 7 elements, 5.817 to 17.423 mm

- lens: US7023623B2/embodiment-1
- source: US7023623B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.817 to 17.423
- f_number: not given
- half_field_deg: 32.85 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using the same". It has 7 elements and 3 aspheric surfaces. The focal length is 5.817
to 17.423 mm, with a half field of 32.85 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.817 | not given | 32.85 | 14.832 | 4.051 | 2.89 | 1.135546 |
| 2 | 10.072 | not given | 19.75 | 6.799 | 10.6 | 1.75 | 1.119135 |
| 3 | 17.423 | not given | 11.6 | 1.097 | 18.856 | 1.82 | 1.098017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 225.905 | 1.5 | 1.75016 / 45.1 | element 1 |
| 2 | 5.766 | 2.663 | air | asphere |
| 3 | 11.648 | 1.63 | 1.84666 / 23.8 | element 2 |
| 4 | 30.495 | d4 | air | stop |
| 5 | infinity | 0.9 | air |  |
| 6 | 7.161 | 1.68 | 1.80431 / 40.9 | element 3, asphere |
| 7 | 126.608 | 0.489 | air |  |
| 8 | 11.95 | 1.87 | 1.7433 / 49.2 | element 4 |
| 9 | -27.949 | 0.7 | 1.84666 / 23.8 | element 5 |
| 10 | 5.026 | 0.629 | air |  |
| 11 | 84.504 | 1.2 | 1.834 / 37.3 | element 6 |
| 12 | -20.572 | d12 | air |  |
| 13 | 16.576 | 1.9 | 1.66556 / 54.8 | element 7, asphere |
| 14 | -67.979 | d14 | air |  |
| 15 | infinity | 2.3 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.817589 | 3.43794E-05 | 3.12408E-07 | -1.38434E-08 | 3.13288E-10 |
| 6 | -0.103669 | -1.80096E-04 | -9.49587E-06 | 1.06823E-06 | -5.88664E-08 |
| 13 | 0 | -8.69685E-05 | 7.80173E-06 | -2.22915E-07 | 1.51594E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.817 | mm | 0.0233 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.072 | mm | 0.0403 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 17.423 | mm | 0.0697 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
