# Zoom lens, 8 elements, 2.95 to 7.95 mm, f/0.95 to 1.89

- lens: US6989941B2/embodiment-1
- source: US6989941B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.95 to 7.95
- f_number: 0.95 to 1.89
- half_field_deg: 62 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 2.95 to 7.95 mm at f/0.95 to 1.89, with a half field of 62 to
22 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.95 | 0.95 | 62 | 10.98 | 8.04 | 1 | 4.063115 |
| 2 | 7.95 | 1.89 | 22 | 1.9 | 0.72 | 8.32 | 4.069846 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.496 | 0.8 | 1.83481 / 42.7 | element 1 |
| 2 | 9.039 | 0.509 | air |  |
| 3 | 10.872 | 0.7 | 1.834 / 37.2 | element 2 |
| 4 | 5.868 | 3.896 | air |  |
| 5 | -10.834 | 1.692 | 1.69895 / 30.1 | element 3 |
| 6 | 10.834 | 2.465 | 1.92286 / 18.9 | element 4 |
| 7 | -57.771 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 8.792 | 5.711 | 1.497 / 81.5 | element 5, asphere |
| 10 | -19.614 | 0.202 | air | asphere |
| 11 | 23.005 | 2.552 | 1.51633 / 64.1 | element 6 |
| 12 | -101.87 | 0.1 | air |  |
| 13 | 21.774 | 0.8 | 1.92286 / 18.9 | element 7 |
| 14 | 8.25 | 1.089 | air |  |
| 15 | 13.755 | 3.267 | 1.6968 / 55.5 | element 8 |
| 16 | -24.188 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -0.2849876 | 4.558098E-04 | -7.633337E-04 | 1.507031E-04 | -7.326967E-06 | -1.490101E-06 | -1.15213E-07 | 6.071938E-08 |
| 10 | 1.1514689 | 5.138096E-04 | -3.482968E-04 | 1.279468E-04 | 1.208003E-05 | -8.305275E-06 | 1.064241E-06 | -3.932436E-08 |

| surface | A10 |
|---|---|
| 9 | -3.926108E-09 |
| 10 | -5.343759E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.95 | mm | 0.0118 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 7.95 | mm | 0.0318 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
