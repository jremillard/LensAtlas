# Camera lens, 8 elements, 1 mm, f/2.08

- lens: US9671586B2/example-1
- source: US9671586B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.08
- half_field_deg: 32.78
- magnification: -0.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 8 elements and one aspheric surface. The focal length is 1
mm at f/2.08, with a half field of 32.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 19.8047 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.78 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.44963 | 0.04352 | 1.5168 / 64.12 | element 1 |
| 2 | 0.58892 | 0.56579 | air |  |
| 3 | 1.15776 | 0.13057 | 1.816 / 46.63 | element 2 |
| 4 | -23.9371 | 0.0087 | air |  |
| 5 | 1.1112 | 0.17409 | 1.816 / 46.63 | element 3 |
| 6 | -0.98386 | 0.04352 | 1.6034 / 38.02 | element 4 |
| 7 | 0.72683 | 0.15233 | air |  |
| 8 | infinity | 0.21326 | air | stop |
| 9 | -0.45306 | 0.04352 | 1.7283 / 28.46 | element 5 |
| 10 | -8.79337 | 0.15233 | 1.713 / 53.89 | element 6 |
| 11 | -0.58572 | 0.0087 | air |  |
| 12 | -10.9935 | 0.08705 | 1.6935 / 53.31 | element 7 |
| 13 | -1.42342 | 0.37924 | air | asphere |
| 14 | 2.61136 | 0.12186 | 1.5168 / 64.12 | element 8 |
| 15 | -7.82505 | 0.43221 | air |  |
| 16 | infinity | 0.0692 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.04352 | air |  |
| 18 | infinity | 0.03047 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.147522 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -14.767 | -3.58049E-01 | 1.89486E+00 | -1.616E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.097 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 32.78 deg | 0.63 | mm | 0.0126 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.05, like the distance of the image.
- The space after surface 13, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
