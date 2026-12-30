# Zoom lens, 8 elements, 3.52 to 8.88 mm

- lens: US8692908B2/table-1
- source: US8692908B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.52 to 8.88
- f_number: not given
- half_field_deg: 65.2 to 28.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image-pickup apparatus and a zoom lens for
the image-pickup apparatus, with distortion correction". It has 8 elements and one aspheric surface.
The focal length is 3.52 to 8.88 mm, with a half field of 65.2 to 28.4 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.52 | not given | 65.2 | 11.5 | 7.75 | 2.4 | 3.454542 |
| 2 | 6.47 | not given | 38.4 | 3.23 | 4.15 | 6 | 3.456906 |
| 3 | 8.88 | not given | 28.4 | 2.33 | 1.2 | 8.95 | 3.458507 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 1 | 1.48749 / 70.2 | element 1 |
| 2 | 7.20738 | 2.74315 | air |  |
| 3 | -179.539 | 1 | 1.48749 / 70.2 | element 2 |
| 4 | 10.49384 | 2.37 | air |  |
| 5 | 9.29148 | 1.6 | 1.761821 / 26.5 | element 3 |
| 6 | 12.36689 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 6.2371 | 2.5 | 1.6935 / 53.2 | element 4, asphere |
| 9 | infinity | 0.8 | 1.698947 / 30.1 | element 5 |
| 10 | 6.16765 | 0.471 | air |  |
| 11 | 14.8436 | 2.4 | 1.603112 / 60.6 | element 6 |
| 12 | -10.2412 | d12 | air |  |
| 13 | 52.4 | 2 | 1.696797 / 55.5 | element 7 |
| 14 | -8.6 | 0.8 | 1.805181 / 25.4 | element 8 |
| 15 | -32.9 | 1.4 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.627256 | -1.46455E-04 | 3.29397E-06 | -6.85706E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.52 | mm | 0.0141 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 6.47 | mm | 0.0259 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 8.88 | mm | 0.0355 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
