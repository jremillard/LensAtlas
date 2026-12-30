# Camera lens, 8 elements, 40 mm, f/3.74

- lens: US8625209B2/table-4
- source: US8625209B2
- example: Table 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40
- f_number: 3.74
- half_field_deg: 20.12
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 8 elements and one aspheric surface.
The focal length is 40 mm at f/3.74, with a half field of 20.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 54.753 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 396.9772 | 0.9 | 1.603001 / 65.44 | element 1 |
| 2 | 15.2617 | 5.4721 | air |  |
| 3 | 33.4435 | 1.6072 | 1.697002 / 48.51 | element 2 |
| 4 | 113.4239 | 8.57623 | air |  |
| 5 | 25.248 | 4.9525 | 1.73077 / 40.51 | element 3 |
| 6 | -94.5888 | 0.1 | air | asphere |
| 7 | 150.3433 | 1.3478 | 1.548144 / 45.89 | element 4 |
| 8 | 23.0988 | 1.3367 | air |  |
| 9 | infinity | 1.6473 | air | stop |
| 10 | -79.2718 | 0.9 | 1.755201 / 27.58 | element 5 |
| 11 | 33.0446 | 3.8964 | 1.5269 / 66.22 | element 6 |
| 12 | -17.8207 | 1.19345 | air |  |
| 13 | 23.7631 | 3 | 1.755201 / 27.58 | element 7 |
| 14 | 21.2531 | 7.0818 | air |  |
| 15 | 86.0327 | 4 | 1.62041 / 60.32 | element 8 |
| 16 | 146.2019 | 79.0015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -43.1761 | 1.35E-05 | -8.6054E-09 | 1.9562E-10 | -1.3612E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | lens table of Table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | lens table of Table 4 in text.md |
| ih | image height of the chief ray, magnitude | 20.12 deg | 14.25 | mm | 0.285 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -1, like the distance of the image.
- The space after surface 4, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
