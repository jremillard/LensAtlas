# Zoom lens, 9 elements, 4.4 to 20.9 mm, f/2.8 to 5.4

- lens: US7522349B2/embodiment-4
- source: US7522349B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 20.9
- f_number: 2.8 to 5.4
- half_field_deg: 39.6 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 9 elements and
3 aspheric surfaces. The focal length is 4.4 to 20.9 mm at f/2.8 to 5.4, with a half field of 39.6
to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 39.6 | 0.8 | 14.48 | 13.73 | 3.11 | 1.86 | 0.798455 |
| 2 | 10 | 4 | 18.6 | 7.86 | 7.41 | 6.66 | 9.3 | 1 | 0.802717 |
| 3 | 20.9 | 5.4 | 9.2 | 12.93 | 2.35 | 1.6 | 16.47 | 1.5 | 0.800022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.611 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 18.847 | 2.98 | 1.6968 / 55.5 | element 2 |
| 3 | 182.273 | d3 | air |  |
| 4 | 45.828 | 0.8 | 1.883 / 40.8 | element 3 |
| 5 | 5.7 | 3.23 | air |  |
| 6 | -15.339 | 1 | 1.8061 / 40.9 | element 4, asphere |
| 7 | 22.643 | 0.3 | air |  |
| 8 | 16.49 | 2.13 | 1.84666 / 23.8 | element 5 |
| 9 | -27.433 | d9 | air |  |
| 10 | 6.689 | 2.7 | 1.58636 / 60.9 | element 6, asphere |
| 11 | -11.872 | 0.1 | air | asphere |
| 12 | 5.9 | 1.52 | 1.48749 / 70.2 | element 7 |
| 13 | 11.816 | 0.8 | 1.84666 / 23.8 | element 8 |
| 14 | 3.68 | d14 | air |  |
| 15 | 17.093 | 2.29 | 1.58913 / 61.2 | element 9 |
| 16 | -18.244 | d16 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.463E-04 | -2.482E-06 | 1.498E-07 | -6.168E-10 |
| 10 | 0 | -8.598E-04 | -2.674E-05 | -3.145E-06 | 0 |
| 11 | 0 | -9.301E-05 | -3.102E-05 | -2.318E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints fB = 0.00 for all positions. The focus lies further behind the last plate, at
  the distance in the table, so the image plane is not at the plate.
- Stop: the patent puts it 0.75 in front of surface 10.
