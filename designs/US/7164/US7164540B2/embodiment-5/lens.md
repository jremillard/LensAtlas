# Zoom lens, 9 elements, 28.5 mm, f/5.3

- lens: US7164540B2/embodiment-5
- source: US7164540B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 5.3
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 28.5 mm at f/5.3, with a half field of 36.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.696 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | -56.953 | 0.1 | air |  |
| 3 | 36.288 | 2.9 | 1.58913 / 61.2 | element 2 |
| 4 | -57.074 | 1.8 | air |  |
| 5 | -16.922 | 1 | 1.804 / 46.6 | element 3, asphere |
| 6 | 10.343 | 2.98 | 1.78472 / 25.7 | element 4 |
| 7 | 40.454 | 3.3 | air |  |
| 8 | 10.875 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 7.647 | 3.7 | 1.58913 / 61.2 | element 6 |
| 10 | -101.328 | 0.2 | air | asphere |
| 11 | 51.984 | 2.36 | 1.51633 / 64.1 | element 7 |
| 12 | -21.403 | 11.75 | air |  |
| 13 | -96.239 | 2.71 | 1.60858 / 27 | element 8, asphere |
| 14 | -22.327 | 3.22 | air | asphere |
| 15 | -9.69 | 1.3 | 1.72916 / 54.7 | element 9 |
| 16 | 8650.45 | 8.275415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.3464E-05 | 4.2469E-07 | -5.041E-09 |
| 10 | 0 | 1.5477E-04 | 9.8126E-07 | -1.0973E-08 |
| 13 | 0 | 6.2569E-05 | 9.761E-07 | 8.106E-09 |
| 14 | 0 | -1.9172E-05 | 1.2386E-06 | 6.0275E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.114 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
