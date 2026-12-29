# Camera lens, 8 elements, 28.8 mm, f/4.12

- lens: US5764421A/example-3
- source: US5764421A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 4.12
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having minimal
aberration fluctuation at short object distance". It has 8 elements and 3 aspheric surfaces. The
focal length is 28.8 mm at f/4.12, with a half field of 36.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 283.8916 | 1.8 | 1.51742 / 52.41 | element 1 |
| 2 | 20.0667 | 5.863 | air |  |
| 3 | 26.7692 | 3.1 | 1.84666 / 23.78 | element 2 |
| 4 | 39.4311 | 15.5065 | air |  |
| 5 | 13.1273 | 3.797 | 1.58313 / 59.36 | element 3, asphere |
| 6 | -15942.0717 | 0.984 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -12.9362 | 1.469 | 1.7555 | element 4 |
| 9 | -171.2007 | 1.129 | air |  |
| 10 | 101.1493 | 3.363 | 1.691 / 54.84 | element 5 |
| 11 | -16.9574 | 0.5 | air | asphere |
| 12 | -37.5345 | 1.493 | 1.804 / 46.57 | element 6 |
| 13 | -29.8849 | 8.1643 | air | asphere |
| 14 | -27.3929 | 2.6 | 1.84666 / 23.78 | element 7 |
| 15 | -17.4501 | 3.255 | air |  |
| 16 | -15.808 | 1.48 | 1.804 / 46.57 | element 8 |
| 17 | -174.6693 | 13.038614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 4.2844E-05 | 6.416E-07 | 1.0302E-08 |
| 11 | 0 | 8.7603E-05 | 5.7262E-07 | 3.2542E-09 |
| 13 | 0 | 7.2383E-06 | 4.8583E-08 | -5.6908E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 13.039 | mm | 0.0522 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
