# Camera lens, 4 elements, 100 mm, f/5

- lens: US5969883A/example-1
- source: US5969883A
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 16.8
- magnification: -0.11024
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens and optical apparatus
using the same". It has 4 elements and 2 aspheric surfaces. The focal length is 100 mm at f/5, with
a half field of 16.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 952.217 from surface 1.
- Stop: 16.171 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.03 | 8.183 | 1.8056 / 30.1 | element 1 |
| 2 | 103.071 | 0.003 | air |  |
| 3 | 29.692 | 11.267 | 1.80334 / 50 | element 2 |
| 4 | 110.176 | 0.671 | air |  |
| 5 | 118.799 | 3.942 | 1.80674 / 24.9 | element 3 |
| 6 | 16.883 | 32.342 | air |  |
| 7 | -142.787 | 13.905 | 1.60629 / 63 | element 4, asphere |
| 8 | -35.167 | 60.002153 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -6.186418E-07 | -2.911871E-10 | -5.307506E-14 | -4.898579E-18 |
| 8 | 0 | -2.95891E-07 | -3.693302E-10 | 4.191468E-14 | 8.029101E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification, -0.11024, and no object distance. The object distance was
  calculated from it.
