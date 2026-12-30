# Camera lens, 8 elements, 28.25 mm, f/2.08

- lens: US5805359A/example-9
- source: US5805359A
- example: Example 9, in text.md
- type: camera lens
- elements: 8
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 8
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.685 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.9251 | 10.04 | 1.48749 / 70.21 | element 1 |
| 2 | 19.3851 | 3.175 | air |  |
| 3 | 29.6952 | 2 | 1.741 / 52.65 | element 2, asphere |
| 4 | 63.4375 | 6.529 | air |  |
| 5 | 63.0315 | 4.28 | 1.7725 / 49.6 | element 3 |
| 6 | -15.6267 | 0.8 | 1.58215 / 42.09 | element 4 |
| 7 | 57.725 | 1.372 | air |  |
| 8 | infinity | 1.475 | air | stop |
| 9 | 123.0481 | 2.524 | 1.62364 / 36.54 | element 5 |
| 10 | 16.4456 | 4.405 | 1.7725 / 49.6 | element 6 |
| 11 | -19.3728 | 2.2 | 1.84666 / 23.88 | element 7 |
| 12 | -31.8861 | 11.576 | air |  |
| 13 | -23.4321 | 3.073 | 1.48749 / 70.21 | element 8, asphere |
| 14 | -961.46 | 9.958927 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.6049E-05 | -1.5919E-07 | 2.0286E-10 | -3.4506E-12 |
| 13 | 1.8226 | -7.4032E-05 | 1.6831E-07 | -1.9821E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
