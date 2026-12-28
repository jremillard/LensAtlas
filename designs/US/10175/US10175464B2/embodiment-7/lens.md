# Zoom lens, 10 elements, 18.19 to 52.33 mm, f/3.65 to 5.8

- lens: US10175464B2/embodiment-7
- source: US10175464B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.19 to 52.33
- f_number: 3.65 to 5.8
- half_field_deg: 36.91 to 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 6 aspheric surfaces. The focal length is 18.19 to 52.33
mm at f/3.65 to 5.8, with a half field of 36.91 to 14.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.19 | 3.65 | 36.91 | 23.84 | 1.5 | 9.2 | 0.53 | 1.45 |
| 2 | 22.74 | 3.91 | 31 | 17.11 | 2.43 | 8.27 | 5.26 | 0.2 |
| 3 | 52.33 | 5.8 | 14.63 | 1 | 5.99 | 4.71 | 27.09 | 0.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.067 | 0.8 | 1.816 / 46.6 | element 1 |
| 2 | 13.74 | 4.01 | air |  |
| 3 | 25.767 | 2.5 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 18.578 | 0.46 | air | asphere |
| 5 | 39.925 | 2.3 | 1.85478 / 24.8 | element 3 |
| 6 | 355.429 | d6 | air |  |
| 7 | 132.954 | 1.43 | 1.48749 / 70.2 | element 4 |
| 8 | -73.984 | 2 | air |  |
| 9 | 10.751 | 3.64 | 1.854 / 40.4 | element 5, asphere |
| 10 | 117.358 | 0.51 | air | asphere |
| 11 | 39.099 | 0.8 | 2.001 / 29.1 | element 6 |
| 12 | 8.711 | 0.73 | air |  |
| 13 | 11.584 | 4.29 | 1.497 / 81.5 | element 7 |
| 14 | -22.597 | 0.2 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 55.694 | 0.8 | 1.72916 / 54.7 | element 8 |
| 17 | 12.387 | d17 | air |  |
| 18 | -92.05 | 1.2 | 1.854 / 40.4 | element 9, asphere |
| 19 | -432.428 | d19 | air | asphere |
| 20 | -306.289 | 4.01 | 1.741 / 52.6 | element 10 |
| 21 | -31.259 | d21 | air |  |
| 22 | infinity | 13.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.65767E-04 | 4.89815E-07 | 3.7871E-10 | -5.33269E-12 | -6.49289E-14 |
| 4 | 0 | -2.28363E-04 | 7.31642E-07 | -1.35248E-09 | -1.49118E-11 | 1.04398E-14 |
| 9 | 0 | -1.06339E-05 | -2.08809E-07 | 1.49869E-09 | 1.13919E-11 | 0 |
| 10 | 0 | 7.40426E-05 | -5.24509E-07 | 8.33767E-09 | -4.77832E-11 | 0 |
| 18 | 0 | -5.69265E-05 | 4.13028E-06 | -1.08753E-07 | 1.62089E-09 | -8.34383E-12 |
| 19 | 0 | -2.79677E-05 | 2.59056E-06 | -5.81221E-08 | 7.66071E-10 | -3.22649E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.19 | mm | 0.0728 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 15.25 | mm | 0.061 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 22.74 | mm | 0.091 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 52.33 | mm | 0.209 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 14 | mm | 0.056 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 13.8881): printed BF is the last spacing d plus the FS-stop
  distance; the paraxial focus differs from it by 0.07-0.11 mm at this position.
