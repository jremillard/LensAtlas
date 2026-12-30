# Camera lens, 7 elements, 28.25 mm, f/2.08

- lens: US5805359A/example-8
- source: US5805359A
- example: Example 8, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.08
- half_field_deg: 37.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.25 mm at f/2.08, with a half field of 37.69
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.687 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6431 | 4.829 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 16.3353 | 4.709 | air |  |
| 3 | 28.5559 | 4.764 | 1.7725 / 49.6 | element 2 |
| 4 | -15.2447 | 0.8 | 1.59551 / 39.21 | element 3 |
| 5 | 32.758 | 1.529 | air |  |
| 6 | infinity | 0.716 | air | stop |
| 7 | 161.5334 | 2.2 | 1.58921 / 41.08 | element 4 |
| 8 | 13.5571 | 5.835 | 1.7725 / 49.6 | element 5 |
| 9 | -11.6513 | 2.2 | 1.8061 / 33.27 | element 6 |
| 10 | -25.0755 | 7.945 | air |  |
| 11 | -15.7322 | 1.65 | 1.48749 / 70.21 | element 7, asphere |
| 12 | -288.3362 | 9.788327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.374E-05 | -1.313E-07 | -1.4094E-10 | -1.0233E-12 |
| 11 | 1.075 | -5.4842E-05 | 3.2652E-07 | -2.9558E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints A8 of surface 11 as +0.29558 x 10^-8. With the minus sign the blur at
  14 mm image height falls from 0.41 to 0.03 mm, and the picture is sharp to the edge, so -0.29558 x
  10^-8 is used.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
