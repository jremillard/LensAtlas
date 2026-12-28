# Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97

- lens: US7289275B2/example-10
- source: US7289275B2
- example: Numerical Example 10, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.69 to 21.6
- f_number: 2.56 to 5.97
- half_field_deg: 32.75 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.69 to 21.6 mm
at f/2.56 to 5.97, with a half field of 32.75 to 7.95 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.56 | 32.75 | 20.33 | 4.02 | 4.33 |
| 2 | 21.6 | 5.97 | 7.95 | 1.8 | 26.52 | 3.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.278 | 1.8 | 1.882997 / 40.8 | element 1 |
| 2 | 5.123 | 2.84 | air | asphere |
| 3 | 9.485 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 16.168 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 13.007 | 1.5 | 1.693501 / 53.2 | element 3 |
| 7 | 690.521 | 0.1 | air |  |
| 8 | 6.185 | 2.25 | 1.696797 / 55.5 | element 4, asphere |
| 9 | -18.336 | 1.6 | 1.901355 / 31.6 | element 5 |
| 10 | 5.092 | 0.81 | air |  |
| 11 | 23.853 | 1.3 | 1.719995 / 50.2 | element 6 |
| 12 | -17.457 | d12 | air |  |
| 13 | 18.33 | 1.6 | 1.48749 / 70.2 | element 7 |
| 14 | -36.938 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.500551 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.57269 | 9.31352E-04 | -9.32116E-07 | 1.10249E-08 | 3.97985E-10 |
| 8 | -0.17787 | 5.38565E-05 | 2.46566E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 21.6 | mm | 0.0864 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions, radii,
  conic constants, thicknesses, aspheric terms.
- The f=12.90 position is left out because its F-number is not printed.
