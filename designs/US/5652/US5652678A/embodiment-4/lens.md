# Zoom lens, 6 elements, 28.8 to 77.6 mm, f/3.4 to 5.81

- lens: US5652678A/embodiment-4
- source: US5652678A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.8 to 77.6
- f_number: 3.4 to 5.81
- half_field_deg: 38.26 to 15.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with function for reducing
vibration". It has 6 elements and one aspheric surface. The focal length is 28.8 to 77.6 mm at f/3.4
to 5.81, with a half field of 38.26 to 15.44 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 28.8 | 3.4 | 38.26 | 39.279 | 42.57634 |
| 2 | 77.6 | 5.81 | 15.44 | 0.99261 | 79.755107 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.649 | 2.2 | 1.77279 | element 1 |
| 2 | 17.777 | 7.977 | air | asphere |
| 3 | 27.222 | 3.8 | 1.80458 | element 2 |
| 4 | 43.912 | d4 | air |  |
| 5 | 26.406 | 3.5 | 1.64 | element 3 |
| 6 | -169.878 | 1.4 | air |  |
| 7 | 22.198 | 3.75 | 1.5168 | element 4 |
| 8 | 269.188 | 0.7 | air |  |
| 9 | -65.583 | 7 | 1.79504 | element 5 |
| 10 | 18.649 | 1.35 | air |  |
| 11 | 141.028 | 2.6 | 1.64831 | element 6 |
| 12 | -30.106 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3118 | -8.9347E-07 | -4.0061E-09 | 8.9063E-12 | -1.0979E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.575 | mm | 0.17 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 79.742 | mm | 0.319 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the stop in the second lens group, without a distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
