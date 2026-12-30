# Zoom lens, 5 elements, 4.7 mm, f/3.5

- lens: US7177096B2/embodiment-9
- source: US7177096B2
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 3.5
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 4.7 mm at f/3.5, with a half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.583 | 0.5 | 1.85 / 40 | element 1 |
| 2 | 3.912 | 1.34 | air |  |
| 3 | 8.149 | 0.89 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 21.546 | 9.29 | air |  |
| 5 | 3.882 | 1.25 | 1.82305 / 45.7 | element 3, asphere |
| 6 | 250 | 1.4 | 1.74649 / 31.7 | element 4 |
| 7 | 2.363 | 1.6 | 1.58636 / 60.9 | element 5 |
| 8 | 18.868 | 5.3 | air | asphere |
| 9 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 10 | infinity | 1.027461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.4448E-04 | -1.2838E-07 | 4.2197E-06 |
| 5 | 0 | -3.6281E-04 | -1.9407E-05 | 0 |
| 8 | 0 | 6.0287E-03 | 1.0162E-03 | 2.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.02 | mm | 0.0097 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
