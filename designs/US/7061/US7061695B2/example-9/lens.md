# Camera lens, 3 elements, 5.3 mm, f/2.8

- lens: US7061695B2/example-9
- source: US7061695B2
- example: Table 9 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.3
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Three element optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 5.3 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.6628 | 1.159 | 1.53 / 55.9 | element 1 |
| 3 | 5.72 | 0.153 | air | asphere |
| 4 | infinity | 0.076 | air |  |
| 5 | infinity | 0.728 | air |  |
| 6 | -1.1197 | 0.698 | 1.583 / 30.1 | element 2, asphere |
| 7 | -1.61415 | -0.316 | air | asphere |
| 8 | infinity | 0.401 | air |  |
| 9 | 8.13254 | 1.765 | 1.53 / 55.9 | element 3 |
| 10 | 9.83558 | 1.273 | air | asphere |
| 11 | infinity | 0.3 | 1.523 / 58.6 | plate |
| 12 | infinity | 0.025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 19.20642 | -1.0243737E-02 | -9.270858E-03 | -1.2141643E-02 | -4.7005287E-03 | 0 | 0 | 0 |
| 6 | 0 | 4.1014658E-02 | 8.1738929E-02 | -3.1897343E-01 | 8.0497156E-01 | -8.6008994E-01 | 3.0775966E-01 | 0 |
| 7 | 0 | 6.4314342E-02 | -5.3249786E-03 | 3.7429655E-02 | -1.9403391E-02 | 3.905023E-03 | 3.341013E-05 | 0 |
| 10 | 0 | -1.8420485E-02 | 1.4508599E-03 | -1.7794895E-04 | 7.0228893E-06 | 2.0077432E-08 | 5.6230036E-09 | 5.99365E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.025 | mm | 0.05 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the focal length only as "about 5.3 mm".
- The table was read by an AI from the text of the patent and traced before it was taken.
