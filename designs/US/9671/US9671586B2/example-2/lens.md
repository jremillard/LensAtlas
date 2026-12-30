# Camera lens, 7 elements, 1 mm, f/2.07

- lens: US9671586B2/example-2
- source: US9671586B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.07
- half_field_deg: 32.97
- magnification: -0.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 7 elements and 2 aspheric surfaces. The focal length is 1
mm at f/2.07, with a half field of 32.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 19.8261 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.97 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.92781 | 0.03505 | 1.5891 / 61.18 | element 1 |
| 2 | 0.51359 | 0.55021 | air | asphere |
| 3 | 0.89544 | 0.21469 | 1.816 / 46.62 | element 2 |
| 4 | -1.10698 | 0.05915 | 1.5814 / 40.98 | element 3 |
| 5 | 3.28604 | 0.16649 | air |  |
| 6 | infinity | 0.30689 | air | stop |
| 7 | -0.5813 | 0.05039 | 1.8052 / 25.45 | element 4 |
| 8 | 6.6419 | 0.14459 | 1.816 / 46.62 | element 5 |
| 9 | -0.85816 | 0.00438 | air |  |
| 10 | -4.65103 | 0.09639 | 1.7725 / 49.62 | element 6 |
| 11 | -1.11529 | 0.43967 | air | asphere |
| 12 | 3.50511 | 0.08763 | 1.755 / 52.32 | element 7 |
| 13 | -68.4765 | 0.67088 | air |  |
| 14 | infinity | 0.06966 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.04381 | air |  |
| 16 | infinity | 0.03067 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.080614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.3144 | 4.91075E-02 | 4.93583E-04 | 1.1287E+00 |
| 11 | -2.1035 | 8.72058E-02 | 3.93067E-01 | 8.22753E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 32.97 deg | 0.64 | mm | 0.0128 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.05, like the distance of the image.
- The space after surface 11, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
