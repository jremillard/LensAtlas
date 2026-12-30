# Zoom lens, 5 elements, 4.4 mm, f/3.4

- lens: US7177096B2/embodiment-3
- source: US7177096B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 3.4
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.4 mm at f/3.4, with a half field of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125 | 0.6 | 1.834 / 40.9 | element 1 |
| 2 | 3.352 | 1.26 | air |  |
| 3 | 12.151 | 1 | 1.84666 / 23.8 | element 2, asphere |
| 4 | -53.712 | 8.08 | air | asphere |
| 5 | 3.063 | 1.66 | 1.65 / 58.6 | element 3 |
| 6 | -8.125 | 1 | 1.834 / 36 | element 4 |
| 7 | 3.002 | 0.15 | air |  |
| 8 | 2.555 | 1.4 | 1.6935 / 53.2 | element 5, asphere |
| 9 | 10.328 | 5.4 | air | asphere |
| 10 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 11 | infinity | 1.051717 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.4832E-03 | -8.5178E-05 | 1.4804E-05 |
| 4 | 0 | -4.1895E-04 | -9.4808E-05 | 0 |
| 8 | 0 | -1.8419E-03 | 4.8973E-04 | -4E-04 |
| 9 | 0 | 1.3482E-02 | 2.5918E-03 | -2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.06 | mm | 0.011 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
