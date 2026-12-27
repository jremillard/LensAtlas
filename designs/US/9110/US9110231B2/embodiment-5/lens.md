# Camera lens, 12 elements, 1 mm, f/1.25

- lens: US9110231B2/embodiment-5
- source: US9110231B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.25
- half_field_deg: 43.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 1 mm at f/1.25, with a half field of 43.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.6641 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4734 | 0.0859 | 1.62041 / 60.3 | element 1 |
| 2 | 0.9395 | 1.0475 | air |  |
| 3 | -1.238 | 0.0687 | 1.84666 / 23.8 | element 2 |
| 4 | 9.6955 | 0.3983 | 1.95375 / 32.3 | element 3 |
| 5 | -1.585 | 0.0043 | air |  |
| 6 | 1.3418 | 0.556 | 1.816 / 46.7 | element 4 |
| 7 | -1.9723 | 0.0515 | 1.72825 / 28.3 | element 5 |
| 8 | 47.1433 | 0.0703 | air |  |
| 9 | infinity | 0.1718 | air | stop |
| 10 | -2.6529 | 0.0515 | 1.64769 / 33.8 | element 6 |
| 11 | 1.3961 | 0.1652 | 2.001 / 29.1 | element 7 |
| 12 | 9.8345 | 0.0749 | air |  |
| 13 | 2.0988 | 0.0881 | 1.8042 / 46.5 | element 8 |
| 14 | 6.106 | 0.2704 | air |  |
| 15 | -2.9141 | 0.0387 | 1.82115 / 24.1 | element 9, asphere |
| 16 | 4.8875 | 0.0974 | air |  |
| 17 | 4.7545 | 0.339 | 1.7433 / 49.2 | element 10 |
| 18 | -0.8785 | 0.0429 | air |  |
| 19 | -1.3546 | 0.2562 | 1.48749 / 70.4 | element 11 |
| 20 | -0.7409 | 0.0515 | 1.82115 / 24.1 | element 12 |
| 21 | -3.0461 | 0.451486 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | -6.39656E-01 | 7.24302E-01 | -1.17882E+01 | 5.08219E+01 | -9.65294E+01 |
| 21 | 0 | -9.70337E-03 | -3.89218E-01 | 1.16112E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0001 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.45147 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.6641 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.968019). The patent means something else, or the number was misread.
