# Zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.88 to 5.59

- lens: US7986467B2/table-13
- source: US7986467B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 10.57
- f_number: 2.88 to 5.59
- half_field_deg: 32.4 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 3.71 to 10.57 mm at f/2.88 to 5.59, with a half field
of 32.4 to 11.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9. The patent says that the rim of this lens on the object side is the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.88 | 32.4 | 1.1 | 8.33 | 1.96 |
| 2 | 6.26 | 3.94 | 19.2 | 3.07 | 3.31 | 5 |
| 3 | 10.57 | 5.59 | 11.65 | 1.1 | 0.6 | 9.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.154 | 0.6 | 1.834 / 37.3 | element 1 |
| 2 | 8.5 | 1.14 | air |  |
| 3 | infinity | 5.5 | 1.834 / 37.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 43.204 | 1.33 | 1.583 / 30 | element 2, asphere |
| 6 | -11.849 | d6 | air | asphere |
| 7 | -10.611 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 8 | 114.179 | d8 | air |  |
| 9 | 2.916 | 1.92 | 1.694 / 53.2 | element 4, asphere, stop |
| 10 | -4.459 | 0.2 | air | asphere |
| 11 | -25.391 | 1.4 | 2.082 / 30.1 | element 5 |
| 12 | 2.638 | d12 | air | asphere |
| 13 | -21.257 | 1.65 | 1.53 / 55.8 | element 6 |
| 14 | -3.915 | 2.18 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.84E-04 | -1.004E-04 | 1.845E-05 | 0 |
| 6 | 0 | 7.315E-05 | -1.199E-04 | 2.429E-05 | -2.329E-07 |
| 7 | 0 | 4.25E-04 | -1.722E-04 | 4.469E-05 | -4.138E-06 |
| 9 | 0 | -2.521E-03 | -1.977E-04 | 2.599E-05 | -3.605E-05 |
| 10 | 0 | 1.596E-02 | -2.265E-03 | 2.361E-05 | 0 |
| 12 | 0 | -4.853E-03 | 3.677E-04 | 4.41E-03 | -1.352E-03 |
| 14 | 0 | 5.343E-03 | -3.445E-04 | 3.5076E-05 | -9.083E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 6.26 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 10.57 | mm | 0.0423 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
