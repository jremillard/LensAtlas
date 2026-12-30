# Zoom lens, 6 elements, 4.4 mm, f/3.6

- lens: US7227695B2/table-1
- source: US7227695B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 3.6
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 6
aspheric surfaces. The focal length is 4.4 mm at f/3.6, with a half field of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 8.6 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 371.737 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 4.285 | 0.93 | air |  |
| 3 | 7.896 | 1 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 36.355 | 8.8 | air | asphere |
| 5 | 3.577 | 1.17 | 1.87408 / 41.3 | element 3, asphere |
| 6 | 250 | 1 | 1.69287 / 29.8 | element 4 |
| 7 | 1.899 | 1.55 | 1.58636 / 60.9 | element 5 |
| 8 | 6.428 | 3.25 | air | asphere |
| 9 | -6.904 | 0.9 | 1.65128 / 38.3 | element 6, asphere |
| 10 | -4.562 | 1 | air | asphere |
| 11 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 12 | infinity | 1.17053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.7957E-04 | 7.287E-05 | -5.9022E-06 |
| 4 | 0 | -1.1275E-03 | 5.576E-05 | -8.8593E-06 |
| 5 | 0 | -2.5165E-04 | -6.8257E-05 | 0 |
| 8 | 0 | 1.0802E-02 | 1.5863E-03 | 2E-05 |
| 9 | 0 | -5.3057E-03 | 7.3506E-04 | 4.4593E-06 |
| 10 | 0 | -2.8029E-03 | 3.843E-04 | 2.5E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.5 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
