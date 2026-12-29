# Camera lens, 4 elements, 28 mm, f/4.62

- lens: US5398136A/embodiment-6
- source: US5398136A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 4.62
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Photographic lens system". It has 4 elements and
3 aspheric surfaces. The focal length is 28 mm at f/4.62.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.233 | 1.153 | 1.64769 / 31.23 | element 1 |
| 2 | 37.825 | 0.807 | air |  |
| 3 | 8.352 | 3.69 | 1.7725 / 49.77 | element 2 |
| 4 | -75.858 | 0.923 | air |  |
| 5 | -13.184 | 1.614 | 1.84666 / 23.62 | element 3, asphere |
| 6 | -15.758 | 1.269 | air | asphere |
| 7 | infinity | 7.842 | air | stop |
| 8 | -6.649 | 1.845 | 1.5834 / 30.23 | element 4 |
| 9 | -10.319 | 11.971828 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 1.189 | 1.1941E-04 | 2.748E-05 | -5.2443E-07 | 4.5205E-10 | 1.0787E-12 |
| 6 | 9.098 | 6.3867E-04 | 4.0871E-05 | -6.1606E-07 | 4.3646E-09 | -1.9069E-13 |
| 9 | -0.46487 | 7.7745E-05 | -6.8463E-06 | 1.5725E-07 | -2.0548E-09 | 8.0756E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
