# Camera lens, 6 elements, 10.3 mm, f/2.91

- lens: US9001441B2/example-6
- source: US9001441B2
- example: Example 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 2.91
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 6 elements and 2 aspheric surfaces.
The focal length is 10.3 mm at f/2.91, with a half field of 39.3 degrees.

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
- Half field: 39.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.4134 | 1.52 | 1.51633 / 64.14 | element 1 |
| 2 | -160.4538 | 2.1336 | air |  |
| 3 | 23.9005 | 1.1 | 1.58313 / 59.38 | element 2 |
| 4 | 4.468 | 3.19 | air | asphere |
| 5 | 8.8845 | 3 | 1.7495 / 35.28 | element 3 |
| 6 | 59.7352 | 0.3 | air |  |
| 7 | infinity | 1.7 | air | stop |
| 8 | infinity | 1.05 | air |  |
| 9 | infinity | 1.25 | air |  |
| 10 | -10.3948 | 1 | 1.8081 / 22.76 | element 4 |
| 11 | 53.0153 | 2.7 | 1.755 / 52.32 | element 5 |
| 12 | -10.8113 | 0.4 | air |  |
| 13 | 22.9281 | 2.99 | 1.59201 / 67.05 | element 6 |
| 14 | -14.0952 | 10.5627 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.11 | air |  |
| 17 | infinity | 1.59 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6862 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.5963 | 2.7434E-04 | 4.0423E-06 | 1.7001E-07 | 1.0858E-08 |
| 14 | -12.0203 | -3.0335E-04 | 1.0309E-05 | -1.5359E-07 | 1.0836E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power |  | 15.45 | mm | 0.0618 | printed | lens table of Example 6 in text.md |
| ih | image height of the chief ray, magnitude | 39.305 deg | 8.2 | mm | 0.164 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
