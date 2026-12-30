# Zoom lens, 6 elements, 4.4 mm, f/3.5

- lens: US7227695B2/embodiment-2
- source: US7227695B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 3.5
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 7
aspheric surfaces. The focal length is 4.4 mm at f/3.5, with a half field of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.95 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.838 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 3.633 | 1.01 | air | asphere |
| 3 | 5.937 | 0.96 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 11.973 | 8.15 | air | asphere |
| 5 | 3.548 | 1.16 | 1.83481 / 42.7 | element 3, asphere |
| 6 | 125 | 1 | 1.6874 / 29.6 | element 4 |
| 7 | 1.999 | 1.8 | 1.59884 / 54.6 | element 5 |
| 8 | 7.987 | 2.99 | air | asphere |
| 9 | -5.409 | 0.9 | 1.63854 / 55.4 | element 6, asphere |
| 10 | -4.1 | 1 | air | asphere |
| 11 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 12 | infinity | 1.266649 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.3085E-05 | -8.5225E-06 | 0 |
| 3 | 0 | -7.7823E-04 | 6.2326E-05 | -1.2357E-05 |
| 4 | 0 | -1.6913E-03 | 2.1552E-05 | -1.6513E-05 |
| 5 | 0 | -3.8972E-04 | -8.9671E-05 | 0 |
| 8 | 0 | 1.0781E-02 | 1.6503E-03 | 2E-05 |
| 9 | 0 | -7.5191E-03 | 6.6822E-04 | 4.4593E-06 |
| 10 | 0 | -4.2498E-03 | 2.4916E-04 | 2.5E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
