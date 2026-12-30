# Zoom lens, 6 elements, 39.1 to 131 mm, f/3.62 to 11.24

- lens: US5528429A/embodiment-3
- source: US5528429A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 131
- f_number: 3.62 to 11.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 6 elements and 5 aspheric surfaces. The focal length is 39.1 to 131 mm at f/3.62 to
11.24. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.62 | not given | 1.5 | 12.702 | 8.811676 |
| 2 | 55 | 4.94 | not given | 5.73 | 8.472 | 20.410452 |
| 3 | 131 | 11.24 | not given | 12.128 | 2.074 | 75.66694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.671 | 1.5 | 1.80741 / 31.59 | element 1 |
| 2 | -34.019 | 1.5 | air |  |
| 3 | 68.124 | 2 | 1.51823 / 58.96 | element 2, asphere |
| 4 | -65.497 | d4 | air |  |
| 5 | 19.271 | 2.5 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 15.46 | 4.669 | air | asphere |
| 7 | 93.387 | 4.9 | 1.5168 / 64.2 | element 4 |
| 8 | -15.313 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -28.022 | 2.397 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -18.622 | 3.186 | air | asphere |
| 12 | -11.005 | 1 | 1.7725 / 49.77 | element 6 |
| 13 | -65.989 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 7.1213E-06 | 0 | 9.9367E-08 | 0 | -7.3631E-10 | 0 |
| 5 | 0 | 0 | -1.0518E-04 | 0 | -1.0874E-06 | 0 | 8.7759E-10 | 0 |
| 6 | 0 | 0 | -8.9939E-05 | 0 | -1.6247E-06 | 0 | 2.3947E-08 | 0 |
| 10 | 0 | -5.1959E-04 | 2.4968E-04 | -4.0581E-05 | 4.6041E-06 | 8.4834E-08 | -4.4497E-08 | -4.2511E-10 |
| 11 | 0 | -5.2687E-04 | 1.3356E-04 | -1.2412E-05 | -3.0313E-07 | 3.8692E-08 | 3.975E-08 | -6.3909E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -3.5881E-12 | 0 | 4.2528E-14 | 0 | 0 | 0 | 0 |
| 5 | 6.5258E-11 | 0 | -1.5595E-12 | 0 | 0 | 0 | 0 |
| 6 | -2.1136E-10 | 0 | -1.6251E-12 | 0 | 6.5829E-16 | 0 | 5.8947E-17 |
| 10 | 3.3876E-10 | 7.9128E-12 | -2.0503E-12 | 6.0303E-16 | 6.4064E-16 | 1.0109E-16 | 1.1619E-17 |
| 11 | 1.4162E-10 | 3.0611E-11 | -1.9509E-12 | -1.5678E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
