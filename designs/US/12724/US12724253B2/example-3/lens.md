# Zoom lens, 10 elements, 3.64 to 17.85 mm, f/1.96 to 5.05

- lens: US12724253B2/example-3
- source: US12724253B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.64 to 17.85
- f_number: 1.96 to 5.05
- half_field_deg: 56.24 to 10.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 10 elements and 2 aspheric surfaces. The focal length is 3.64 to 17.85 mm at
f/1.96 to 5.05, with a half field of 56.24 to 10.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.64 | 1.96 | 56.24 | 20.17 | 0.81 | 0.92 |
| 2 | 10.16 | 3.41 | 18.2 | 4.99 | 2.38 | 8.98 |
| 3 | 17.85 | 5.05 | 10.26 | 0.89 | 5.54 | 15.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.824 | 0.66 | 1.804 / 46.5 | element 1 |
| 2 | 9.455 | 4.24 | air |  |
| 3 | -16.906 | 0.6 | 1.6993 / 51.1 | element 2 |
| 4 | 12.794 | 0.26 | air |  |
| 5 | 15.208 | 1.89 | 1.95906 / 17.5 | element 3 |
| 6 | 83.82 | d6 | air |  |
| 7 | infinity | 0.18 | air | stop |
| 8 | 10.864 | 2.35 | 1.59201 / 67 | element 4, asphere |
| 9 | -26.966 | 1.88 | air | asphere |
| 10 | 14.568 | 1.98 | 1.95375 / 32.3 | element 5 |
| 11 | -15.399 | 0.87 | 1.85478 / 24.8 | element 6 |
| 12 | 7.401 | 3.3 | air |  |
| 13 | 11.993 | 2.1 | 1.497 / 81.5 | element 7 |
| 14 | -12.195 | d14 | air |  |
| 15 | -26.067 | 1.12 | 1.92286 / 18.9 | element 8 |
| 16 | -13.596 | 0.99 | air |  |
| 17 | -9.228 | 0.6 | 2.001 / 29.1 | element 9 |
| 18 | -25.318 | d18 | air |  |
| 19 | 12.116 | 0.86 | 1.8515 / 40.8 | element 10 |
| 20 | 17.551 | 2.61 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | -1.73438 | -9.56202E-06 |
| 9 | -1.01922 | 8.83438E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.64 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.13 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 56.24 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.16 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.13 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.85 | mm | 0.0714 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.13 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 4.14971), `bf_2` (calculated 4.18472), `bf_3` (calculated
  4.21322): printed BF is the sum of the printed distances behind the last lens; the paraxial focus
  of the printed rows differs slightly at this position.
