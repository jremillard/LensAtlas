# Camera lens, 9 elements, 1 mm, f/1.45

- lens: US9081166B2/embodiment-6
- source: US9081166B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.45
- half_field_deg: 14.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and one aspheric
surface. The focal length is 1 mm at f/1.45, with a half field of 14.33 degrees.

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
- Half field: 14.3346 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5651 | 0.1269 | 1.83481 / 42.7 | element 1 |
| 2 | 3.1783 | 0.0024 | air |  |
| 3 | 0.5337 | 0.0391 | 2.00272 / 19.3 | element 2 |
| 4 | 0.6402 | 0.0447 | air |  |
| 5 | 1.8063 | 0.0242 | 1.84666 / 23.8 | element 3 |
| 6 | 0.3201 | 0.1009 | 1.525 / 70.3 | element 4 |
| 7 | 1.308 | 0.0502 | air | asphere |
| 8 | infinity | 0.0242 | air | stop |
| 9 | 1.5818 | 0.0145 | 1.56732 / 42.8 | element 5 |
| 10 | 0.3989 | 0.2505 | air |  |
| 11 | 0.5618 | 0.0527 | 1.8042 / 46.5 | element 6 |
| 12 | -2.3773 | 0.0218 | air |  |
| 13 | -8.6592 | 0.0145 | 1.69895 / 30 | element 7 |
| 14 | 0.5301 | 0.0667 | air |  |
| 15 | 0.8749 | 0.0714 | 2.001 / 29.1 | element 8 |
| 16 | -0.7653 | 0.0321 | air |  |
| 17 | -0.5793 | 0.0145 | 1.72825 / 28.3 | element 9 |
| 18 | 1.6181 | 0.285104 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 1.61902E+00 | -3.36504E-01 | 9.06181E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9998 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.2851 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
