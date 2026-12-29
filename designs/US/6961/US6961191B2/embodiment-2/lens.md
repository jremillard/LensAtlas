# Miniature camera lens, 3 elements, 6 mm, f/4.8

- lens: US6961191B2/embodiment-2
- source: US6961191B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 4.8
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Single focus lens". It has 3
elements and 4 aspheric surfaces. The focal length is 6 mm at f/4.8, with a half field of 28.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.87 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0613 | 2 | 1.755 / 52.3 | element 1 |
| 2 | 22.0996 | 1.74 | air |  |
| 3 | -1.5385 | 1 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.8678 | 0.1 | air | asphere |
| 5 | 2.6527 | 1.65 | 1.50869 / 56 | element 3, asphere |
| 6 | 3.4812 | 1.84 | air | asphere |
| 7 | infinity | 1 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.002167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.1798 | 0 | -3.7487E-02 | 0 | 1.389E-02 | 0 | -1.8509E-03 | 0 |
| 4 | -4.0881 | 0 | -6.6236E-02 | 0 | 3.1347E-02 | 0 | -6.5751E-03 | 0 |
| 5 | -4.2406 | 3.6658E-03 | -3.8015E-02 | 3.0168E-02 | -1.2383E-02 | 6.643E-03 | -3.5E-03 | 9.7369E-04 |
| 6 | -1.9217 | 2.3564E-02 | -5.4381E-02 | 7.8752E-03 | 8.2521E-03 | -2.3741E-03 | -9E-04 | 5.1435E-04 |

| surface | A10 |
|---|---|
| 3 | 1.4069E-04 |
| 4 | 5.87E-04 |
| 5 | -1.0569E-04 |
| 6 | -7.0501E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
