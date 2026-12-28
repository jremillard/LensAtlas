# Zoom lens, 20 elements, 10.77 to 20.39 mm, f/2.59 to 2.83

- lens: US11194138B2/example-1
- source: US11194138B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.77 to 20.39
- f_number: 2.59 to 2.83
- half_field_deg: 87.7 to 42.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 20 elements and 2 aspheric surfaces. The focal length is 10.77 to 20.39 mm at
f/2.59 to 2.83, with a half field of 87.7 to 42.56 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d34 |
|---|---|---|---|---|---|
| 1 | 10.77 | 2.59 | 87.7 | 55.3 | 41.59 |
| 2 | 20.39 | 2.83 | 42.56 | 4.73 | 67.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.662 | 3.5 | 1.91082 / 35.3 | element 1 |
| 2 | 32.5 | 23.66 | air |  |
| 3 | 398.271 | 2.1 | 1.59282 / 68.6 | element 2 |
| 4 | 64.454 | 10.72 | air |  |
| 5 | -84.065 | 2 | 1.59522 / 67.7 | element 3 |
| 6 | 41.252 | 15.88 | 1.762 / 40.1 | element 4 |
| 7 | -66.249 | 3.08 | air |  |
| 8 | -48.343 | 2.2 | 1.59522 / 67.7 | element 5 |
| 9 | 46.899 | 2.64 | air |  |
| 10 | 67.951 | 9.4 | 1.57501 / 41.5 | element 6, asphere |
| 11 | -124.361 | 5.19 | air |  |
| 12 | -68.304 | 1.8 | 1.59522 / 67.7 | element 7 |
| 13 | 133.428 | 4.36 | 1.762 / 40.1 | element 8 |
| 14 | -385.931 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 493.304 | 5.45 | 1.95375 / 32.3 | element 9 |
| 17 | -46.058 | 1.4 | 1.92286 / 18.9 | element 10 |
| 18 | -656.581 | 5.44 | air |  |
| 19 | -629.12 | 1.75 | 1.95375 / 32.3 | element 11 |
| 20 | 30.714 | 6.2 | 1.85896 / 22.7 | element 12 |
| 21 | -313.967 | 1.55 | air |  |
| 22 | 32.711 | 7.96 | 1.456 / 90.3 | element 13 |
| 23 | -101.745 | 12.1 | air | asphere |
| 24 | -46.6 | 1.4 | 1.7725 / 49.6 | element 14 |
| 25 | 68.661 | 10.35 | 1.43875 / 94.7 | element 15 |
| 26 | -32.683 | 0.8 | air |  |
| 27 | 67.058 | 12.37 | 1.43875 / 94.7 | element 16 |
| 28 | -25.793 | 1.8 | 1.72916 / 54.7 | element 17 |
| 29 | -65.607 | 3 | air |  |
| 30 | -110.632 | 1.9 | 1.7725 / 49.6 | element 18 |
| 31 | 110.632 | 7.43 | 1.43875 / 94.7 | element 19 |
| 32 | -59.558 | 1 | air |  |
| 33 | 84.489 | 4.37 | 1.59349 / 67 | element 20 |
| 34 | -2825.008 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 7.78151E-07 | 2.96474E-09 | -9.89601E-12 | 1.96147E-14 | -1.33549E-17 |
| 23 | 0 | 2.04982E-06 | -1.1314E-09 | 4.59318E-12 | -2.39441E-14 | 3.5754E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.77 | mm | 0.0431 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.59 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 87.7 deg, position 1 | 14.82 | mm | 0.296 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.39 | mm | 0.0816 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.97 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.56 deg, position 2 | 14.82 | mm | 0.296 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
