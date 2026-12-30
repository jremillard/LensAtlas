# Camera lens, 13 elements, 34.928 mm, f/1.44

- lens: US10302898B2/example-3
- source: US10302898B2
- example: Example 3, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.928
- f_number: 1.44
- half_field_deg: 33.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Imaging lens system, imaging optical device,
and digital appliance". It has 13 elements and 4 aspheric surfaces. The focal length is 34.928 mm at
f/1.44, with a half field of 33.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 262.077 | 3.2 | 1.618 / 63.4 | element 1 |
| 2 | 32.284 | 22.99 | air |  |
| 3 | -31.141 | 3.2 | 1.8052 / 25.5 | element 2 |
| 4 | 59.02 | 11.86 | 1.7725 / 49.6 | element 3 |
| 5 | -47.34 | 0.3 | air |  |
| 6 | 107.712 | 8.39 | 1.9229 / 20.9 | element 4 |
| 7 | -91.206 | 0.3 | air |  |
| 8 | 48.513 | 5.96 | 1.8042 / 46.5 | element 5 |
| 9 | 121.143 | 1.13 | air |  |
| 10 | 99.753 | 7.09 | 1.497 / 81.6 | element 6 |
| 11 | -86.62 | 2.4 | 1.7847 / 25.7 | element 7 |
| 12 | 174.957 | 4.44 | air |  |
| 13 | infinity | 1.54 | air | stop |
| 14 | 36.561 | 1.6 | 1.8467 / 23.8 | element 8 |
| 15 | 23.422 | 14.1 | air |  |
| 16 | 55.047 | 2.66 | 1.7234 / 38 | element 9 |
| 17 | -2526.037 | 4.5 | air |  |
| 18 | -30.592 | 1.3 | 1.8052 / 25.5 | element 10 |
| 19 | 175.456 | 2.18 | air |  |
| 20 | 138.556 | 7 | 1.7308 / 40.5 | element 11, asphere |
| 21 | -28.448 | 3.48 | air | asphere |
| 22 | 412.068 | 1.6 | 1.8467 / 23.8 | element 12 |
| 23 | 52.964 | 1.55 | air |  |
| 24 | 61.068 | 5.24 | 1.8074 / 40.4 | element 13, asphere |
| 25 | -189.472 | 23.48 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | 1.76919E-06 | 1.97882E-09 | -5.72553E-12 | 2.47498E-14 | 0 |
| 21 | 0 | 5.39507E-06 | 6.00518E-09 | -1.63658E-11 | 5.85953E-14 | 0 |
| 24 | 0 | -5.39449E-06 | 1.64107E-09 | 1.05226E-11 | 3.32679E-14 | 0 |
| 25 | 0 | -4.64267E-06 | 3.20482E-10 | 3.9058E-11 | -5.8373E-14 | 1.5608E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.928 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.48 | mm | 0.0939 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it.
