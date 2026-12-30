# Camera lens, 6 elements, 24.6 mm, f/2.8

- lens: US8503110B2/example-5
- source: US8503110B2
- example: Example 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.6
- f_number: 2.8
- half_field_deg: 30.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system, wide-angle lens, optical apparatus
equipped with lens system, and method for manufacturing lens system". It has 6 elements and one
aspheric surface. The focal length is 24.6 mm at f/2.8, with a half field of 30.66 degrees.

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
- Half field: 30.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9408 | 1.2 | 1.618 / 63.38 | element 1 |
| 2 | 9.9956 | 1.2 | air |  |
| 3 | 13.6758 | 3.6 | 1.8061 / 40.94 | element 2 |
| 4 | -19.1927 | 1 | 1.60342 / 38.02 | element 3 |
| 5 | 20.5406 | 1.2 | air |  |
| 6 | infinity | 4.6 | air | stop |
| 7 | -8.2347 | 1 | 1.80518 / 25.43 | element 4 |
| 8 | -28.5271 | 3.6 | 1.713 / 53.85 | element 5 |
| 9 | -9.9156 | 0.1 | air |  |
| 10 | 275.9669 | 2.8 | 1.6935 / 53.22 | element 6 |
| 11 | -22.582 | 24.964813 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 11 | -1.5188 | 6.6015E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.6 | mm | 0.0984 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 24.965 | mm | 0.0999 | printed | lens table of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 30.66 deg | 14.2 | mm | 0.284 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
