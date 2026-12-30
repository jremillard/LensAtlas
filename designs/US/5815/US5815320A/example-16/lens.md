# Zoom lens, 10 elements, 36.11 to 101.58 mm, f/3.87

- lens: US5815320A/example-16
- source: US5815320A
- example: Example 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.11 to 101.58
- f_number: 3.87 to 8.28
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 36.11 to 101.58 mm at f/3.87. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 36.11 | 3.87 | not given | 0.8 | 3.2 | 14.1 | 6.23293 |
| 2 | not given | 5.73 | not given | 5.94 | 6.26 | 6.77 | 24.922701 |
| 3 | 101.58 | 8.28 | not given | 13.98 | 5.49 | 0.87 | 54.134363 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.746 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -148.929 | 0.15 | air |  |
| 3 | 28.469 | 2.77 | 1.60311 / 60.7 | element 2 |
| 4 | -171.588 | d4 | air |  |
| 5 | 664.184 | 1 | 1.48749 / 70.2 | element 3 |
| 6 | 29.527 | 2.6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -13.837 | 0.8 | 1.48749 / 70.2 | element 4 |
| 9 | -56.653 | 0.73 | air |  |
| 10 | 19.774 | 2.05 | 1.80518 / 25.4 | element 5 |
| 11 | 267.805 | 2.11 | air |  |
| 12 | 30.993 | 0.98 | 1.80518 / 25.4 | element 6 |
| 13 | 9.562 | 5.56 | 1.58313 / 59.4 | element 7 |
| 14 | -22.733 | d14 | air | asphere |
| 15 | -23.622 | 2.8 | 1.84666 / 23.8 | element 8 |
| 16 | -17.496 | 0.18 | air |  |
| 17 | -23.624 | 1.35 | 1.6968 / 55.5 | element 9 |
| 18 | -207.051 | 2.78 | air |  |
| 19 | -28.694 | 1.55 | 1.6968 / 55.5 | element 10 |
| 20 | -1961.185 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 5.79115E-05 | 1.52487E-07 | -4.84236E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.11 | mm | 0.144 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 101.58 | mm | 0.406 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- The patent prints 39.26, 64.17 and 106.32 as focal lengths over the variable spaces. They belong
  to another example: 36.11 to 101.58 in the heading fits.
