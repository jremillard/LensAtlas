# Zoom lens, 15 elements, 16.48 mm, f/3.61

- lens: US8934177B2/embodiment-7
- source: US8934177B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: 3.61
- half_field_deg: 36.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 15 elements and 5 aspheric surfaces. The
focal length is 16.48 mm at f/3.61, with a half field of 36.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.075 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.583 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.4784 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.8535 | 8.7347 | 1.72916 / 54.7 | element 2 |
| 3 | -512.6669 | 0.1558 | 1.5134 / 52.9 | element 3 |
| 4 | -304.5243 | 1 | air | asphere |
| 5 | -397.8613 | 0.95 | 1.91082 / 35.2 | element 4 |
| 6 | 12.4001 | 4.0782 | air |  |
| 7 | -36.8354 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 29.8226 | 0.15 | air |  |
| 9 | 21.4226 | 2.4453 | 1.94595 / 18 | element 6 |
| 10 | 152.7599 | 27.1226 | air |  |
| 11 | 13.3786 | 2.9743 | 1.68893 / 31.2 | element 7 |
| 12 | 93.1307 | 0.15 | air |  |
| 13 | 26.7101 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.7675 | 3.188 | 1.5067 / 70.5 | element 9 |
| 15 | 182.2093 | 1.6847 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 31.4085 | 3.1759 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.0847 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | -17.9639 | 3.172 | air |  |
| 20 | 84.6386 | 0.6 | 1.91082 / 35.2 | element 12 |
| 21 | 13.831 | 2.2255 | air |  |
| 22 | -10.4918 | 0.5 | 1.7725 / 49.6 | element 13 |
| 23 | -298.9475 | 3.1856 | 1.7495 / 35 | element 14 |
| 24 | -12.1238 | 15.2488 | air |  |
| 25 | 22.3049 | 5.3083 | 1.5067 / 70.5 | element 15 |
| 26 | -197.8531 | 14.651971 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.7974E-06 | -7.72513E-10 | 2.7998E-09 | -1.91853E-11 |
| 7 | 0 | 8.95817E-06 | -1.69053E-07 | 2.7998E-09 | -1.91853E-11 |
| 15 | 0 | 9.04034E-05 | 2.64355E-07 | 1.05251E-09 | 1.55268E-11 |
| 17 | 0 | -9.397E-06 | 3.07229E-07 | -1.73352E-08 | 3.49429E-10 |
| 26 | 0 | 1.13537E-05 | -4.86506E-08 | 2.04889E-11 | 3.98788E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4801 | mm | 0.0659 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 36.583 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.652). The
  patent means something else, or the number was misread.
- The space after surface 4, 10, 15, 19, 24 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
