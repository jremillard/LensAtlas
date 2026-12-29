# Zoom lens, 3 elements, 39.3 to 68.2 mm, f/3.6 to 6

- lens: US5327290A/example-12
- source: US5327290A
- example: Example 12, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 68.2
- f_number: 3.6 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 3 elements and 5 aspheric surfaces. The focal length is 39.3 to 68.2 mm at f/3.6 to 6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 24.881 | 11.087049 |
| 2 | 51.8 | 4.7 | not given | 18.64 | 25.704466 |
| 3 | 68.2 | 6 | not given | 13.9 | 44.946424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.265 | 2.737 | 1.84666 / 23.82 | element 1, asphere |
| 2 | -134.812 | 6.647 | air | asphere |
| 3 | 443.093 | 4.479 | 1.5168 / 64.2 | element 2 |
| 4 | -13.153 | d4 | air | asphere |
| 5 | -32.438 | 1.044 | 1.729 / 53.48 | element 3, asphere |
| 6 | 115.276 | d6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.17535 | -2.9592E-05 | 1.2066E-07 | -2.0055E-08 | 8.2177E-10 | -1.1741E-11 |
| 2 | 1.3617 | 2.7941E-05 | 5.4904E-07 | 9.8187E-10 | 8.4612E-12 | -1.1309E-12 |
| 4 | 0.3359 | 4.3666E-05 | 4.2178E-08 | 7.1801E-10 | 1.8344E-11 | 1.3664E-13 |
| 5 | 1.6567 | 2.4062E-05 | -2.1968E-07 | 1.3828E-09 | -8.8598E-12 | 1.3382E-14 |
| 6 | 0.3573 | 1.7944E-06 | 5.5391E-08 | -1.8417E-09 | 1.1461E-11 | -2.7114E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 51.8 | mm | 0.207 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
