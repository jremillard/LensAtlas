# Camera lens, 6 elements, 10.3 mm, f/2.89

- lens: US9001441B2/example-4
- source: US9001441B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 2.89
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 6 elements and 2 aspheric surfaces.
The focal length is 10.3 mm at f/2.89, with a half field of 39.3 degrees.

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
| 1 | 290.4936 | 1 | 1.5168 / 64.11 | element 1 |
| 2 | -290.7707 | 1.2865 | air |  |
| 3 | 19.6032 | 1.1 | 1.58913 / 61.15 | element 2 |
| 4 | 4.4561 | 3.25 | air | asphere |
| 5 | 9.1671 | 3.75 | 1.7495 / 35.28 | element 3 |
| 6 | 79.1129 | 0.3 | air |  |
| 7 | infinity | 1.7 | air | stop |
| 8 | infinity | 1.05 | air |  |
| 9 | infinity | 1.25 | air |  |
| 10 | -11.3274 | 1.15 | 1.8081 / 22.76 | element 4 |
| 11 | 44.4829 | 2.75 | 1.755 / 52.32 | element 5 |
| 12 | -11.5221 | 0.5 | air |  |
| 13 | 23.9759 | 3 | 1.59201 / 67.02 | element 6 |
| 14 | -14.2191 | 10.5135 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.11 | air |  |
| 17 | infinity | 1.59 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.3952 | -2.4225E-05 | -1.1037E-05 | 5.0943E-07 | -1.892E-08 |
| 14 | -12.3728 | -3.1719E-04 | 1.0532E-05 | -1.6628E-07 | 1.2559E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power |  | 15.38 | mm | 0.0615 | printed | lens table of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 39.305 deg | 8.2 | mm | 0.164 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
