# Camera lens, 6 elements, 10.3 mm, f/2.94

- lens: US9001441B2/example-7
- source: US9001441B2
- example: Example 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 2.94
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 6 elements and 2 aspheric surfaces.
The focal length is 10.3 mm at f/2.94, with a half field of 39.3 degrees.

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
| 1 | 307.5313 | 1.2 | 1.48749 / 70.23 | element 1 |
| 2 | -307.5947 | 2.1354 | air |  |
| 3 | 21.9567 | 1.1 | 1.58313 / 59.38 | element 2 |
| 4 | 4.5581 | 3.45 | air | asphere |
| 5 | 9.6306 | 3.05 | 1.7495 / 35.28 | element 3 |
| 6 | 292.4663 | 0.3 | air |  |
| 7 | infinity | 1.7 | air | stop |
| 8 | infinity | 1.05 | air |  |
| 9 | infinity | 1.25 | air |  |
| 10 | -8.9112 | 1 | 1.8081 / 22.76 | element 4 |
| 11 | 506.5428 | 2.7 | 1.755 / 52.32 | element 5 |
| 12 | -9.3793 | 0.4 | air |  |
| 13 | 21.0314 | 2.97 | 1.497 / 81.61 | element 6 |
| 14 | -13.3938 | 10.699 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.11 | air |  |
| 17 | infinity | 1.59 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6645 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.8021 | 4.8517E-04 | 5.1785E-06 | 2.7432E-07 | 2.013E-09 |
| 14 | -13.8217 | -4.2055E-04 | 1.6915E-05 | -2.973E-07 | 2.4991E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface with power |  | 15.56 | mm | 0.0622 | printed | lens table of Example 7 in text.md |
| ih | image height of the chief ray, magnitude | 39.305 deg | 8.2 | mm | 0.164 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
