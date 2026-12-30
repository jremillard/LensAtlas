# Miniature camera lens, 3 elements, 6.3 mm, f/3.5

- lens: US7307799B2/embodiment-3
- source: US7307799B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 3.5
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by PENTAX Corporation from the patent "Imaging optical system". It has 3
elements and 5 aspheric surfaces. The focal length is 6.3 mm at f/3.5, with a half field of 29.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.433 | 1.33 | 1.691 / 56.3 | element 1, asphere |
| 2 | -2.974 | 0.1 | air | asphere |
| 3 | 5.66 | 1.23 | 1.83291 / 24.1 | element 2 |
| 4 | 2.056 | 1.99 | air | asphere |
| 5 | 4.664 | 2.17 | 1.52538 / 56.3 | element 3, asphere |
| 6 | 10.163 | 0.67 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.308954 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.7716E-02 | -6.2865E-03 | 3.8626E-04 | 0 |
| 2 | 0 | 5.0528E-04 | -3.7597E-03 | 0 | 0 |
| 4 | 0 | -2.5028E-02 | 2.8395E-03 | -8.2932E-04 | -1.4358E-04 |
| 5 | 0 | -6.0209E-03 | 2.356E-04 | -1.0452E-05 | 0 |
| 6 | 0 | 1.3621E-04 | -5.1099E-04 | 1E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
