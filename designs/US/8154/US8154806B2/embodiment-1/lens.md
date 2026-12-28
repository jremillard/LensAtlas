# Zoom lens, 8 elements, 5.59 to 30.18 mm, f/2.89 to 5.89

- lens: US8154806B2/embodiment-1
- source: US8154806B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.59 to 30.18
- f_number: 2.89 to 5.89
- half_field_deg: 35.24 to 7.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 5.59 to 30.18 mm at f/2.89 to
5.89, with a half field of 35.24 to 7.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.59 | 2.89 | 35.245 | 1.05 | 21.01 | 7.01 | 1.36 | 1.231125 |
| 2 | 14.22 | 4.21 | 15.525 | 10.88 | 6.54 | 10.57 | 3.96 | 1.249252 |
| 3 | 30.18 | 5.89 | 7.455 | 17.86 | 1.16 | 21.16 | 5.16 | 1.296497 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.217 | 2.42 | 1.8275 / 51.5 | element 1 |
| 2 | -44.785 | 0.1 | 1.62524 / 25.2 | element 2 |
| 3 | -131.025 | d3 | air | asphere |
| 4 | -4374.26 | 0.8 | 1.975 / 39.5 | element 3, asphere |
| 5 | 6.723 | 1.92 | air | asphere |
| 6 | 11.042 | 1.93 | 2.14353 / 17.8 | element 4, asphere |
| 7 | 19.55 | d7 | air | asphere |
| 8 | infinity | 0.6 | air | stop |
| 9 | 6.088 | 1.74 | 1.603 / 65.4 | element 5, asphere |
| 10 | -37.905 | 0.1 | air | asphere |
| 11 | 5.05 | 1.03 | 1.497 / 81.5 | element 6 |
| 12 | 7.289 | 0.5 | 1.80518 / 25.4 | element 7 |
| 13 | 3.659 | 0.87 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 12.524 | 1.6 | 1.755 / 71.5 | element 8, asphere |
| 16 | 41.812 | d16 | air | asphere |
| 17 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.9 | air |  |
| 19 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -25.7862 | 8.92397E-07 | -3.59355E-08 | 2.2412E-10 | 1.59301E-14 |
| 4 | -438949 | 5.04189E-05 | -1.40263E-06 | 9.10798E-10 | -9.40047E-12 |
| 5 | -0.0588638 | -3.10606E-04 | 4.32625E-06 | 8.70835E-08 | -8.91268E-09 |
| 6 | -0.73042 | -3.69138E-04 | 5.12918E-06 | 5.43993E-08 | -2.46468E-09 |
| 7 | -1.68898 | -3.60528E-04 | 1.04839E-06 | 5.52864E-08 | -1.81285E-09 |
| 9 | 0.278651 | -5.44811E-04 | -1.62341E-05 | -8.74172E-07 | -6.47382E-08 |
| 10 | -48.4672 | 1.23662E-05 | -8.98014E-06 | -4.33506E-07 | -6.77911E-08 |
| 15 | -7.40304 | -3.20456E-04 | -3.99343E-06 | 2.3428E-08 | 9.93317E-09 |
| 16 | -32.0274 | -8.83431E-04 | 4.43177E-06 | 1.38524E-07 | 5.30069E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.59 | mm | 0.0224 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.22 | mm | 0.0569 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 30.18 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
