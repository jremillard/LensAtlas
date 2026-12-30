# Camera lens, 4 elements, 6.41 mm, f/2.81

- lens: US8238043B2/embodiment-1
- source: US8238043B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.41
- f_number: 2.81
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging lens system and imaging apparatus". It
has 4 elements and 2 aspheric surfaces. The focal length is 6.41 mm at f/2.81, with a half field of
32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.91 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.04 | 1.6 | 1.923 / 20.8 | element 1 |
| 2 | 1.83 | 1.82 | air |  |
| 3 | infinity | 0.1 | air | stop |
| 4 | 7.29 | 1.8 | 1.835 / 42.7 | element 2 |
| 5 | -2.06 | 0.5 | 1.699 / 30 | element 3 |
| 6 | 9.73 | 0.68 | air |  |
| 7 | -12.48 | 2.26 | 1.694 / 53.2 | element 4, asphere |
| 8 | -3.33 | 4.93 | air | asphere |
| 9 | infinity | 0.8 | 1.517 / 64.2 |  |
| 10 | infinity | -0.033868 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -6.477E-03 | -6.558E-04 | -4.552E-04 | 1.66E-04 | -3.695E-05 |
| 8 | 0.23 | 1.247E-03 | -1.264E-05 | -1.282E-05 | 3.513E-06 | -4.279E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.41 | mm | 0.0256 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
