# Camera lens, 6 elements, 4.35 mm, f/2.4

- lens: US5999338A/embodiment-6
- source: US5999338A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.4
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 6 elements and
2 aspheric surfaces. The focal length is 4.35 mm at f/2.4, with a half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 2.3 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 381 | 2.6 | 1.6966 / 53.1 | element 1, asphere |
| 2 | -25.534 | 0.2 | air | asphere |
| 3 | -26.421 | 0.7 | 1.77621 / 49.4 | element 2 |
| 4 | 4.521 | 1.8 | air |  |
| 5 | 13.931 | 2.5 | 1.85504 / 23.6 | element 3 |
| 6 | -14.273 | 4.6 | air |  |
| 7 | -15.199 | 0.7 | 1.85504 / 23.6 | element 4 |
| 8 | 4.746 | 3.4 | 1.71615 / 53.7 | element 5 |
| 9 | -6.135 | 0.2 | air |  |
| 10 | 10.048 | 2.5 | 1.83962 / 42.8 | element 6 |
| 11 | -94.263 | 2 | air |  |
| 12 | infinity | 2.3 | 1.51825 / 63.8 |  |
| 13 | infinity | 2.716606 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.909541E-04 | -8.001176E-06 | 4.050043E-08 | 7.635682E-10 |
| 2 | 0 | 1.01723E-03 | -3.73648E-05 | 5.042474E-07 | -2.393882E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.22 | mm | 0.0249 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the third and the fourth lens.
- Index: the patent says that the index is at the d line, but all 6 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51825 is the glass or plastic with 1.51633 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
