# Zoom lens, 5 elements, 39 to 78 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-11
- source: US5283693A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 78
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 7 aspheric surfaces. The focal length is 39 to 78 mm at f/4.6 to 5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 39 | 4.6 | not given | 25.768 | 53.737938 |
| 2 | 55.1 | 5.2 | not given | 12.726 | 68.576913 |
| 3 | 78 | 5.6 | not given | 3.5 | 89.570186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.798 | 1.5 | 1.744 / 44.93 | element 1, asphere |
| 2 | 14.122 | 5.5 | air | asphere |
| 3 | 52.871 | 5 | 1.70055 / 30.11 | element 2 |
| 4 | -201.597 | d4 | air | asphere |
| 5 | 17.271 | 6.8 | 1.58913 / 61.11 | element 3, asphere |
| 6 | -843.732 | 5.67 | air |  |
| 7 | -45.779 | 3.5 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 400.336 | 6 | air | asphere |
| 9 | -51.732 | 3.6 | 1.5168 / 64.2 | element 5, asphere |
| 10 | -26.792 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.7314E-05 | -1.1099E-07 | 1.2451E-09 | -7.2864E-12 | 2.6533E-14 |
| 2 | 0 | -2.368E-05 | -1.5564E-07 | -1.177E-09 | 6.929E-12 | 3.4891E-14 |
| 4 | 0 | -2.5119E-05 | 3.4222E-08 | -6.7319E-10 | 3.7125E-12 | -2.0868E-14 |
| 5 | 0 | 2.0886E-06 | 6.579E-08 | -6.4905E-10 | 6.5032E-12 | -2.6549E-14 |
| 7 | 0 | -2.2551E-05 | 2.2428E-08 | 4.6396E-10 | 6.1312E-12 | 5.6137E-14 |
| 8 | 0 | 2.4322E-05 | 1.0926E-07 | 1.1323E-09 | 1.5914E-11 | 1.4505E-13 |
| 9 | 0 | -3.1514E-06 | -7.9866E-08 | 8.6102E-10 | 2.9418E-12 | 7.0709E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 55.1 | mm | 0.22 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
