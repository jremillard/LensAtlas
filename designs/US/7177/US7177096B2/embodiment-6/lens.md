# Zoom lens, 5 elements, 4.7 mm, f/3.7

- lens: US7177096B2/embodiment-6
- source: US7177096B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 3.7
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 4.7 mm at f/3.7, with a half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.85 / 40 | element 1 |
| 2 | 3.787 | 1.14 | air |  |
| 3 | 8.272 | 0.85 | 1.83293 / 24.1 | element 2, asphere |
| 4 | 48.25 | 6.92 | air |  |
| 5 | 3.352 | 1.17 | 1.81 / 41 | element 3, asphere |
| 6 | 250 | 1 | 1.81836 / 24.6 | element 4 |
| 7 | 3.153 | 1.35 | 1.58636 / 60.9 | element 5 |
| 8 | 13.802 | 5.1 | air | asphere |
| 9 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 10 | infinity | 1.032507 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.6256E-04 | 2.2543E-05 | 5.1293E-06 |
| 5 | 0 | -1.8802E-04 | -1.3073E-05 | 0 |
| 8 | 0 | 1.1451E-02 | 2.5577E-03 | 2.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.02 | mm | 0.016 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
