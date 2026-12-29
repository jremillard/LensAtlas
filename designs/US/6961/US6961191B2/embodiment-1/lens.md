# Miniature camera lens, 3 elements, 6.13 mm, f/4.8

- lens: US6961191B2/embodiment-1
- source: US6961191B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.13
- f_number: 4.8
- half_field_deg: 28.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Single focus lens". It has 3
elements and 4 aspheric surfaces. The focal length is 6.13 mm at f/4.8, with a half field of 28.45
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
- Stop: 0.88 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6684 | 2 | 1.48749 / 70.4 | element 1 |
| 2 | 46.1708 | 1.76 | air |  |
| 3 | -1.3669 | 1 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.7581 | 0.1 | air | asphere |
| 5 | 2.4462 | 1.65 | 1.50869 / 56 | element 3, asphere |
| 6 | 3.0652 | 1.84 | air | asphere |
| 7 | infinity | 1 | 1.5168 / 64.2 |  |
| 8 | infinity | -0.001066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.3107 | 0 | -4.1808E-02 | 0 | 1.3571E-02 | 0 | -1.8601E-03 | 0 |
| 4 | -3.2145 | 0 | -6.7017E-02 | 0 | 3.0785E-02 | 0 | -6.7234E-03 | 0 |
| 5 | -3.3181 | -1.2792E-03 | -3.7406E-02 | 2.996E-02 | -1.2381E-02 | 6.6544E-03 | -3.4E-03 | 9.5797E-04 |
| 6 | -1.9217 | 2.3564E-02 | -5.4381E-02 | 7.8752E-03 | 8.2521E-03 | -2.3741E-03 | -9E-04 | 5.1435E-04 |

| surface | A10 |
|---|---|
| 3 | 1.4069E-04 |
| 4 | 5.6865E-04 |
| 5 | -1.0389E-04 |
| 6 | -7.0501E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.13 | mm | 0.0245 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
