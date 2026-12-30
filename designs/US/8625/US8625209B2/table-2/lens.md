# Camera lens, 10 elements, 40 mm, f/2.88

- lens: US8625209B2/table-2
- source: US8625209B2
- example: Table 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40
- f_number: 2.88
- half_field_deg: 19.49
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 10 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/2.88, with a half field of 19.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 29.4731 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.49 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.8201 | 4.5 | 1.79504 / 28.69 | element 1 |
| 2 | 33.9496 | 1 | air |  |
| 3 | 30.3963 | 2 | 1.743997 / 44.78 | element 2 |
| 4 | 13.0095 | 6 | air |  |
| 5 | -134.2675 | 1.5 | 1.620411 / 60.29 | element 3 |
| 6 | 34.2828 | 1 | air | asphere |
| 7 | 30.0455 | 3 | 1.62299 / 58.22 | element 4 |
| 8 | -831.3457 | 6.7884 | air |  |
| 9 | -103.8283 | 5 | 1.7725 / 49.61 | element 5, asphere |
| 10 | -12.4216 | 1 | 1.66446 / 35.91 | element 6 |
| 11 | 290.6485 | 13.66598 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -48.4187 | 3 | 1.5168 / 64.12 | element 7 |
| 14 | -27.6028 | 0.2717 | air |  |
| 15 | 77.0555 | 4 | 1.49782 / 82.56 | element 8 |
| 16 | -38.4386 | 11.737 | air |  |
| 17 | 32.4189 | 1.5 | 1.75692 / 31.59 | element 9 |
| 18 | 22.4877 | 2 | air |  |
| 19 | -119.4108 | 2 | 1.48749 / 70.45 | element 10 |
| 20 | -36.8363 | 78.9961 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 4.4028 | -3.54778E-05 | -1.19811E-07 | 6.25359E-10 | -5.81834E-12 |
| 9 | 61.7848 | -2.809E-05 | 7.0281E-08 | -1.61839E-09 | 1.05385E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | lens table of Table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -1, like the distance of the image.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
