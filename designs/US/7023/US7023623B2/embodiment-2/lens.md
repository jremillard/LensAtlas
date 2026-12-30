# Zoom lens, 7 elements, 5.816 to 17.425 mm

- lens: US7023623B2/embodiment-2
- source: US7023623B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.816 to 17.425
- f_number: not given
- half_field_deg: 32.85 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using the same". It has 7 elements and 3 aspheric surfaces. The focal length is 5.816
to 17.425 mm, with a half field of 32.85 to 11.6 degrees. The table gives 3 positions.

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
| 1 | 5.816 | not given | 32.85 | 16.026 | 4.612 | 3.26 | 1.136089 |
| 2 | 10.069 | not given | 19.8 | 7.298 | 11.097 | 2.397 | 1.123129 |
| 3 | 17.425 | not given | 11.6 | 1.65 | 20.149 | 2.099 | 1.109869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.431 | 1.5 | 1.75016 / 45.1 | element 1 |
| 2 | 5.701 | 2.641 | air | asphere |
| 3 | 11.48 | 1.73 | 1.84666 / 23.8 | element 2 |
| 4 | 29.922 | d4 | air | stop |
| 5 | infinity | 0.9 | air |  |
| 6 | 7.625 | 1.68 | 1.80431 / 40.9 | element 3, asphere |
| 7 | 97.314 | 0.954 | air |  |
| 8 | 11.929 | 1.4 | 1.7725 / 49.6 | element 4 |
| 9 | -35.487 | 0.7 | 1.84666 / 23.8 | element 5 |
| 10 | 5.473 | 0.657 | air |  |
| 11 | infinity | 1.2 | 1.834 / 37.3 | element 6 |
| 12 | -17.928 | d12 | air |  |
| 13 | 17.116 | 1.8 | 1.66556 / 54.8 | element 7, asphere |
| 14 | -86.399 | d14 | air |  |
| 15 | infinity | 2.3 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.780185 | 7.44081E-06 | 4.90696E-07 | -2.4458E-08 | 3.97293E-10 |
| 6 | -0.172315 | -1.48634E-04 | -4.38984E-06 | 3.50644E-07 | -1.69741E-08 |
| 13 | 0 | -7.76937E-05 | 8.93374E-06 | -4.34486E-07 | 8.55719E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.816 | mm | 0.0233 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.069 | mm | 0.0403 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 17.425 | mm | 0.0697 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
