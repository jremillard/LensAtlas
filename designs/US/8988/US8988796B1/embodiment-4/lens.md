# Wide-angle lens, 4 elements, 1.15 mm, f/2.22

- lens: US8988796B1/embodiment-4
- source: US8988796B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.15
- f_number: 2.22
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.15 mm at f/2.22, with a half field of 48.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.999 | 0.2 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.789 | 0.021 | air | asphere |
| 3 | infinity | 0.037 | air | stop |
| 4 | 1.606 | 0.471 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.543 | 0.184 | air | asphere |
| 6 | -0.207 | 0.209 | 1.634 / 23.8 | element 3, asphere |
| 7 | -0.393 | 0.03 | air | asphere |
| 8 | 0.747 | 0.319 | 1.535 / 55.7 | element 4, asphere |
| 9 | 4.607 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -22.996 | -2.1353E-01 | -3.688E+00 | 5.2789E+01 | -6.4083E+02 | 4.0983E+03 | -1.4631E+04 | 2.0715E+04 |
| 2 | 34.247 | -2.067E+00 | -3.6063E+01 | 6.9201E+02 | -4.8238E+03 | -1.6432E+05 | 3.1882E+06 | -1.7563E+07 |
| 4 | 9.8701 | -2.2221E+00 | -8.7081E+00 | 1.4888E+02 | -8.2602E+03 | 1.329E+05 | -1.1481E+06 | 3.7732E+06 |
| 5 | -0.42975 | -6.3795E-01 | -6.5092E+00 | 4.6114E+01 | -4.7532E+02 | 3.0044E+03 | -1.0679E+04 | 1.3828E+04 |
| 6 | -1.0439 | 4.2327E+00 | -3.4551E+00 | -1.0303E+02 | 1.597E+03 | -8.9315E+03 | 2.3054E+04 | -2.3558E+04 |
| 7 | -2.0056 | -9.7476E-01 | 1.0236E+01 | -3.761E+01 | 1.662E+02 | -4.9093E+02 | 6.8046E+02 | -3.401E+02 |
| 8 | -0.64024 | -8.3147E-01 | 2.1761E+00 | -4.8336E+00 | 5.0397E+00 | -4.1411E+00 | 3.4069E+00 | -1.6576E+00 |
| 9 | -3.3636 | 1.0958E+00 | -1.7086E+00 | 1.3575E+00 | -2.6285E+00 | 4.3863E+00 | -3.3963E+00 | 9.5967E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.15 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -46.83 | mm | 0.375 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.81 | mm | 0.00648 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.22 | mm | 0.00976 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
