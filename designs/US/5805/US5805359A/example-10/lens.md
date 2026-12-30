# Camera lens, 9 elements, 28.24 mm, f/2.08

- lens: US5805359A/example-10
- source: US5805359A
- example: Example 10, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.24
- f_number: 2.08
- half_field_deg: 37.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 9
elements and 3 aspheric surfaces. The focal length is 28.24 mm at f/2.08, with a half field of 37.55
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.548 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.0467 | 1.85 | 1.60717 / 40.26 | element 1 |
| 2 | 22.8105 | 6.695 | air | asphere |
| 3 | 128.5307 | 1.3 | 1.497 / 81.61 | element 2 |
| 4 | 26.7744 | 2.025 | air |  |
| 5 | 29.0729 | 5.227 | 1.801 / 34.97 | element 3 |
| 6 | 4926.3414 | 10.616 | air |  |
| 7 | 28.5297 | 4.687 | 1.80518 / 25.43 | element 4, asphere |
| 8 | 11.2876 | 7.334 | 1.603 / 65.48 | element 5 |
| 9 | 300.5721 | 1 | air |  |
| 10 | infinity | 1.55 | air | stop |
| 11 | -45.7434 | 1.943 | 1.54041 / 51 | element 6 |
| 12 | 15.6189 | 4.014 | 1.7725 / 49.6 | element 7 |
| 13 | -144.5286 | 0.221 | air |  |
| 14 | 80.4465 | 2.496 | 1.795 / 45.29 | element 8 |
| 15 | -44.4001 | 12.595 | air |  |
| 16 | -14.5662 | 1.65 | 1.62045 / 38.12 | element 9, asphere |
| 17 | -39.6495 | 9.833515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.3864 | 3.1056E-06 | -1.8594E-08 | 9.1239E-11 | -1.9778E-13 |
| 7 | 0 | 1.2792E-06 | -5.2811E-08 | 5.684E-10 | -2.4022E-12 |
| 16 | 0.5704 | -2.7588E-05 | 2.2412E-07 | -3.5098E-09 | 1.4958E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.24 | mm | 0.113 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
