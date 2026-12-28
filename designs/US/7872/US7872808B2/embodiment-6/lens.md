# Zoom lens, 8 elements, 5 to 43 mm, f/2.61 to 5.69

- lens: US7872808B2/embodiment-6
- source: US7872808B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 43
- f_number: 2.61 to 5.69
- half_field_deg: 37.74 to 5.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 5 to 43 mm at f/2.61 to 5.69,
with a half field of 37.74 to 5.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.61 | 37.74 | 0.66 | 22.33 | 7.9 | 1.36 | 1.49252 |
| 2 | 18.03 | 4 | 12.11 | 9.59 | 5.2 | 13.84 | 5.35 | 1.516944 |
| 3 | 43 | 5.69 | 5.14 | 18.27 | 0.87 | 25.66 | 5.77 | 1.586096 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.101 | 2.72 | 1.8352 / 53 | element 1 |
| 2 | -37.751 | 0.05 | 1.62524 / 25.2 | element 2 |
| 3 | -76.547 | d3 | air | asphere |
| 4 | -79.361 | 0.8 | 1.975 / 39.5 | element 3, asphere |
| 5 | 6.667 | 1.72 | air | asphere |
| 6 | 11.421 | 1.93 | 2.2326 / 16.9 | element 4, asphere |
| 7 | 19.378 | d7 | air | asphere |
| 8 | infinity | -0.6 | air | stop |
| 9 | 5.955 | 1.74 | 1.56907 / 71.3 | element 5, asphere |
| 10 | -26.905 | 0.1 | air | asphere |
| 11 | 4.894 | 1.03 | 1.497 / 81.5 | element 6 |
| 12 | 6.594 | 0.5 | 1.84666 / 23.8 | element 7 |
| 13 | 3.662 | d13 | air |  |
| 14 | 12.826 | 1.6 | 1.864 / 40.6 | element 8, asphere |
| 15 | 34.161 | d15 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -14.8466 | 2.87228E-06 | -8.79263E-09 | 2.51719E-10 | -1.54032E-12 |
| 4 | 0 | 5.3728E-05 | -9.08964E-07 | -3.68035E-09 | 5.08614E-12 |
| 5 | -0.119849 | -2.98474E-04 | 7.05238E-06 | 3.60471E-08 | -7.80864E-09 |
| 6 | 0 | -3.75392E-04 | 5.73545E-06 | 5.14023E-08 | -1.63039E-09 |
| 7 | 0 | -3.67488E-04 | 2.20513E-06 | 7.67983E-08 | -1.71934E-09 |
| 9 | 0.345515 | -6.33851E-04 | -1.32764E-05 | -5.92384E-07 | 0 |
| 10 | -16.1756 | 1.15946E-04 | -1.38644E-06 | 0 | 0 |
| 14 | -5.73577 | -3.1246E-04 | -2.91859E-06 | -1.2131E-08 | -2.71496E-09 |
| 15 | 0 | -7.57966E-04 | 2.24396E-06 | -1.2451E-08 | -2.64574E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 18.03 | mm | 0.0721 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 43 | mm | 0.172 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
