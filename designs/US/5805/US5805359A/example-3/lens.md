# Camera lens, 8 elements, 28.25 mm, f/2.88

- lens: US5805359A/example-3
- source: US5805359A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.88
- half_field_deg: 37.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 28.25 mm at f/2.88, with a half field of 37.55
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
- Half field: 37.546 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.5055 | 2 | 1.52249 / 59.79 | element 1 |
| 2 | 19.9011 | 13.269 | air |  |
| 3 | 29.1262 | 2.5 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 19.5699 | 0.699 | air |  |
| 5 | 20.9244 | 5.818 | 1.7725 / 49.6 | element 3 |
| 6 | -17.4414 | 0.83 | 1.58267 / 46.33 | element 4 |
| 7 | 69.1493 | 2.95 | air |  |
| 8 | infinity | 2.932 | air | stop |
| 9 | -109.8322 | 2 | 1.62364 / 36.54 | element 5 |
| 10 | 32.772 | 5.945 | 1.744 / 44.79 | element 6 |
| 11 | -10.2665 | 2.7 | 1.80518 / 25.43 | element 7 |
| 12 | -21.9703 | 13.056 | air |  |
| 13 | -12.6035 | 1.65 | 1.48749 / 70.21 | element 8, asphere |
| 14 | -27.3282 | 9.888926 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.8662E-05 | -9.0746E-08 | 4.2961E-11 | -1.3627E-12 |
| 13 | 0.0209 | -5.209E-05 | 1.0416E-06 | -1.034E-08 | 4.5398E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
