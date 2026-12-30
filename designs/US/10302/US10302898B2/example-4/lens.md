# Camera lens, 13 elements, 35.122 mm, f/1.44

- lens: US10302898B2/example-4
- source: US10302898B2
- example: Example 4, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.122
- f_number: 1.44
- half_field_deg: 33.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Imaging lens system, imaging optical device,
and digital appliance". It has 13 elements and 4 aspheric surfaces. The focal length is 35.122 mm at
f/1.44, with a half field of 33.05 degrees.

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
- Half field: 33.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18931.519 | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | 32.814 | 24.43 | air |  |
| 3 | -28.665 | 3.2 | 1.8467 / 23.8 | element 2 |
| 4 | 190.595 | 10.78 | 1.8348 / 42.7 | element 3 |
| 5 | -39.035 | 0.3 | air |  |
| 6 | 129.308 | 7.27 | 1.9229 / 20.9 | element 4 |
| 7 | -99.038 | 0.3 | air |  |
| 8 | 48.348 | 3.57 | 1.8042 / 46.5 | element 5 |
| 9 | 58.221 | 0.3 | air |  |
| 10 | 44.196 | 8.84 | 1.5928 / 68.6 | element 6 |
| 11 | -160.937 | 2.4 | 1.8052 / 25.5 | element 7 |
| 12 | 117.347 | 4.89 | air |  |
| 13 | infinity | 2.8 | air | stop |
| 14 | 51.208 | 1.6 | 1.8467 / 23.8 | element 8 |
| 15 | 25.819 | 12.59 | air |  |
| 16 | 43.029 | 2.17 | 1.7234 / 38 | element 9 |
| 17 | 76.039 | 6.33 | air |  |
| 18 | -27.288 | 1.3 | 1.8052 / 25.5 | element 10 |
| 19 | -76.133 | 1 | air |  |
| 20 | 490.049 | 7 | 1.7308 / 40.5 | element 11, asphere |
| 21 | -28.327 | 3.45 | air | asphere |
| 22 | -182.41 | 1.6 | 1.9212 / 24 | element 12 |
| 23 | 65.301 | 0.75 | air |  |
| 24 | 61.096 | 6.42 | 1.8074 / 40.4 | element 13, asphere |
| 25 | -80.356 | 23.5 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | 1.07032E-06 | 2.10443E-09 | -7.08199E-12 | 8.42071E-14 | 0 |
| 21 | 0 | 6.44678E-06 | 1.06067E-08 | -4.43496E-11 | 1.5912E-13 | 0 |
| 24 | 0 | -5.84651E-06 | 2.02183E-08 | -7.43287E-11 | 1.91357E-13 | 0 |
| 25 | 0 | -3.49051E-06 | 8.72883E-09 | 2.49023E-11 | -1.73432E-13 | 5.3983E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.122 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.5 | mm | 0.094 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it.
