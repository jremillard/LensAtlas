# Zoom lens, 5 elements, 39.3 to 77.6 mm, f/4.1 to 7.7

- lens: US5424870A/embodiment-5
- source: US5424870A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 77.6
- f_number: 4.1 to 7.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 39.3 to 77.6 mm at f/4.1 to 7.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.1 | not given | 2 | 17.308 | 10.83903 |
| 2 | 55.3 | 5.6 | not given | 3.8 | 11.648 | 25.734577 |
| 3 | 77.6 | 7.7 | not given | 7.5 | 7.433 | 44.526655 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.756 | 2.426 | 1.5168 / 64.2 | element 1 |
| 2 | 18.761 | 1.4 | air |  |
| 3 | -63.943 | 1 | 1.7552 / 27.51 | element 2 |
| 4 | -57.715 | d4 | air |  |
| 5 | -24.364 | 5 | 1.8335 / 21 | element 3, asphere |
| 6 | -41.907 | 5.776 | air |  |
| 7 | 47.566 | 2.801 | 1.5168 / 64.2 | element 4 |
| 8 | -19.233 | d8 | air | asphere |
| 9 | -24.253 | 1.5 | 1.7425 / 52.47 | element 5, asphere |
| 10 | 151.467 | d10 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 3.3721 | 4.6134E-07 | 2.8938E-07 | -1.5511E-08 | 6.0835E-11 | 7.0871E-12 |
| 8 | -1.62062 | 4.3647E-06 | -2.6203E-07 | 5.0781E-09 | -1.6543E-11 | -4.9386E-13 |
| 9 | -0.42909 | -2.8486E-07 | 1.1955E-07 | 8.6884E-09 | -1.3559E-10 | 5.3816E-13 |
| 10 | -14.614 | -1.927E-05 | 4.4761E-07 | -1.2581E-09 | -1.3658E-11 | 6.5682E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 55.3 | mm | 0.221 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
