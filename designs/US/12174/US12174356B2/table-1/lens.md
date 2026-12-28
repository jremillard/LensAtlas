# Zoom lens, 7 elements, 15.46 to 43.65 mm, f/4.16 to 6.5

- lens: US12174356B2/table-1
- source: US12174356B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.46 to 43.65
- f_number: 4.16 to 6.5
- half_field_deg: 38.73 to 17.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capturing apparatus
including the same". It has 7 elements and 3 aspheric surfaces. The focal length is 15.46 to 43.65
mm at f/4.16 to 6.5, with a half field of 38.73 to 17.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 15.46 | 4.16 | 38.73 | 36.48 | 1.54 | 8.25 | 26.19 |
| 2 | 24 | 4.92 | 29.65 | 17.48 | 1.6 | 8.19 | 34.03 |
| 3 | 43.65 | 6.5 | 17.38 | 0.92 | 2.61 | 7.18 | 49.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.305 | 1.15 | 1.63854 / 55.4 | element 1 |
| 2 | 14.228 | 8.51 | air |  |
| 3 | -1000 | 2 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 54.155 | 0.7 | air | asphere |
| 5 | 201.759 | 2.26 | 1.84666 / 23.8 | element 3 |
| 6 | -109.647 | d6 | air |  |
| 7 | 154.918 | 1.8 | 1.51742 / 52.4 | element 4 |
| 8 | -41.663 | 1.69 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 13.449 | 3.04 | 1.59522 / 67.7 | element 5 |
| 11 | 519.4 | d11 | air |  |
| 12 | -462.121 | 0.6 | 1.84666 / 23.8 | element 6 |
| 13 | 29.053 | d13 | air |  |
| 14 | -144.347 | 1.64 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -64.118 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -6.16999E-05 | 9.64091E-08 | -6.24666E-10 | 1.15838E-11 | 5.52161E-14 |
| 4 | 0 | -7.5802E-05 | -6.07857E-10 | 1.24373E-09 | -5.09126E-12 | -7.700126E-15 |
| 14 | 0 | -8.02055E-05 | -6.36693E-07 | -8.04272E-10 | -6.04362E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.46 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.19 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.73 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.03 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.65 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.18 | mm | 0.197 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.38 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `ih_2` (calculated 13.0036): the printed height is that without distortion.
