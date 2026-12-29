# Zoom lens, 6 elements, 36.2 mm, f/3.8

- lens: US5479295A/embodiment-4
- source: US5479295A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.2
- f_number: 3.8
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 6 elements and one
aspheric surface. The focal length is 36.2 mm at f/3.8, with a half field of 30.3 degrees.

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
- Half field: 30.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.0064 | 2.01 | 1.72 / 50.2 | element 1 |
| 2 | 38.2403 | 1.26 | air |  |
| 3 | -18.0504 | 2.51 | 1.79668 / 45.4 | element 2 |
| 4 | 15.4694 | 5.02 | 1.5186 / 70 | element 3 |
| 5 | -18.4163 | 0.13 | air |  |
| 6 | 45.9519 | 2.39 | 1.58913 / 61.1 | element 4 |
| 7 | -22.3814 | 1.8 | air |  |
| 8 | infinity | 12.7994 | air | stop |
| 9 | -29.23758 | 3.14 | 1.73077 / 40.5 | element 5, asphere |
| 10 | -20.1298 | 4.4 | air |  |
| 11 | -11.0843 | 1.51 | 1.6968 / 55.6 | element 6 |
| 12 | -55.7871 | 8.837757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | -2.675 | 1.764E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.2 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.8125 | mm | 0.0353 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
