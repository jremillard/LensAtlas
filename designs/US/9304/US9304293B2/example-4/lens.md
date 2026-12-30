# Camera lens, 4 elements, 1.115 mm, f/2.88

- lens: US9304293B2/example-4
- source: US9304293B2
- example: Example 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.115
- f_number: 2.88
- half_field_deg: 32.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta, Inc. from the patent "Imaging lens, imaging apparatus and mobile
terminal device". It has 4 elements and one aspheric surface. The focal length is 1.115 mm at
f/2.88, with a half field of 32.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1768 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.463 | 0.1392 | 1.56587 / 34.99 | element 1, asphere |
| 2 | infinity | 0.205 | 1.5169 / 61.89 | stop |
| 3 | infinity | 0.05 | 1.56494 / 34.99 | element 2 |
| 4 | 0.7131 | 0.1934 | air |  |
| 5 | 1.0165 | 0.0733 | 1.56587 / 34.99 | element 3 |
| 6 | infinity | 0.1 | 1.5169 / 61.89 |  |
| 7 | infinity | 0.1489 | 1.51617 / 55.99 | element 4 |
| 8 | 1.9846 | 0.0851 | air |  |
| 9 | infinity | 0.4 | 1.4714 / 66.01 |  |
| 10 | infinity | 0.0337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.4539 | -7.24831E-01 | 5.42784E+00 | -9.58421E+00 | -1.33157E+02 | 2.6364E+03 | -3.73321E+04 | 2.24055E+05 | 9.5531E+05 | -2.59728E+07 |
| 4 | -100.86 | 1.64973E+00 | 2.31647E+00 | 0 | 4.4976E+01 | -1.97183E+03 | 1.23904E+04 | 2.49476E+05 | 9.5531E+05 | -2.59728E+07 |
| 5 | -35.0689 | 0 | -3.67584E-01 | 0 | -3.05948E+01 | 5.9369E+02 | -5.98207E+03 | 3.31288E+04 | -9.31231E+04 | 1.04191E+05 |
| 8 | 3.08075 | 0 | -1.31342E+00 | 0 | -4.36704E+00 | 3.52088E+01 | -1.27175E+02 | 1.00962E+02 | 2.54701E+02 | -3.05267E+02 |

| surface | A18 |
|---|---|
| 1 | -3.57101E+08 |
| 4 | -3.57101E+08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1147 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.4095 | mm | 0.028 | printed | lens table of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 32.1768 deg | 0.714 | mm | 0.0143 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
