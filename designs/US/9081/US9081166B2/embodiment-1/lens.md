# Camera lens, 10 elements, 1 mm, f/1.46

- lens: US9081166B2/embodiment-1
- source: US9081166B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.46
- half_field_deg: 14.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 10 elements and 5 aspheric
surfaces. The focal length is 1 mm at f/1.46, with a half field of 14.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2496 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7364 | 0.0457 | 1.84666 / 23.8 | element 1 |
| 2 | 1.1862 | 0.0036 | air |  |
| 3 | 0.5185 | 0.1121 | 1.713 / 53.9 | element 2 |
| 4 | 2.4557 | 0.0718 | air |  |
| 5 | 2.6224 | 0.0182 | 1.84666 / 23.8 | element 3 |
| 6 | 0.3451 | 0.0932 | 1.58699 / 59.5 | element 4 |
| 7 | 1.9898 | 0.0437 | air | asphere |
| 8 | infinity | 0.0242 | air | stop |
| 9 | 2.5203 | 0.0194 | 1.7433 / 49.2 | element 5 |
| 10 | 0.3778 | 0.1341 | air |  |
| 11 | 0.5381 | 0.0561 | 1.76801 / 49.2 | element 6, asphere |
| 12 | -5.6426 | 0.0294 | air | asphere |
| 13 | -3.2784 | 0.052 | 1.76182 / 26.6 | element 7 |
| 14 | 0.9375 | 0.0162 | air |  |
| 15 | -121.726 | 0.043 | 1.76801 / 49.2 | element 8, asphere |
| 16 | -1.0302 | 0.0592 | air | asphere |
| 17 | 0.5977 | 0.0461 | 1.92286 / 20.9 | element 9 |
| 18 | 2.3513 | 0.1298 | air |  |
| 19 | -0.2876 | 0.0145 | 1.69895 / 30 | element 10 |
| 20 | -0.6291 | 0.199764 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.89214E+00 | -9.00977E-01 | 2.07279E+01 | 0 |
| 11 | 0 | 4.3589E-01 | -1.71833E+01 | 3.53203E+01 | -2.2045E+03 |
| 12 | 0 | 2.29105E+00 | -3.77847E+01 | 3.00788E+02 | -2.469E+03 |
| 15 | 0 | 1.18022E+01 | -5.84875E+01 | 6.47057E+02 | 1.16652E+03 |
| 16 | 0 | 6.48047E+00 | -4.96636E+01 | 4.46478E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0002 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.19977 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
