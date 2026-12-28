# Zoom lens, 11 elements, 18.538 to 53.339 mm, f/3.6 to 5.77

- lens: US10935772B2/table-7
- source: US10935772B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.538 to 53.339
- f_number: 3.6 to 5.77
- half_field_deg: 38.59 to 14.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 11
elements and 3 aspheric surfaces. The focal length is 18.538 to 53.339 mm at f/3.6 to 5.77, with a
half field of 38.59 to 14.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.538 | 3.605 | 38.587 | 43.626 | 2.45 | 6.788 | 35.683 |
| 2 | 28.896 | 4.55 | 26.428 | 20.912 | 4.207 | 8.311 | 43.942 |
| 3 | 53.339 | 5.767 | 14.755 | 1.273 | 10.084 | 7.45 | 55.891 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 664.2203 | 2 | 1.59201 / 67.02 | element 1 |
| 2 | 12.4206 | 9.063 | air | asphere |
| 3 | 99.0474 | 1.7 | 1.834 / 37.34 | element 2 |
| 4 | 44.9342 | 0.382 | air |  |
| 5 | 27.4552 | 4.648 | 1.76182 / 26.61 | element 3 |
| 6 | 82.1402 | d6 | air |  |
| 7 | 27.5225 | 4.248 | 1.61881 / 63.85 | element 4, asphere |
| 8 | 341.9552 | 3.733 | air | asphere |
| 9 | 41.6779 | 1 | 1.84666 / 23.78 | element 5 |
| 10 | 17.589 | 4.766 | 1.5168 / 64.2 | element 6 |
| 11 | -20.4065 | 1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -43.889 | 2.597 | 1.84666 / 23.78 | element 7 |
| 14 | -13.2199 | 1 | 1.8042 / 46.5 | element 8 |
| 15 | 29.7835 | d15 | air |  |
| 16 | -217.0738 | 2.391 | 1.497 / 81.61 | element 9 |
| 17 | -18.3135 | 0.3 | air |  |
| 18 | 63.0476 | 2.475 | 1.497 / 81.61 | element 10 |
| 19 | -21.336 | 1 | 1.83481 / 42.72 | element 11 |
| 20 | -161.5834 | d20 | air |  |
| 21 | infinity | 2 | 1.5168 / 64.2 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.864 | 9.368E-06 | 2.0539E-09 | 4.6218E-11 | 7.4937E-15 |
| 7 | 0 | -1.1011E-05 | 5.5255E-08 | -2.4435E-09 | 0 |
| 8 | 0 | 2.2843E-05 | 7.6512E-08 | -2.528E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.538 | mm | 0.0742 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.587 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 28.896 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 53.339 | mm | 0.213 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
