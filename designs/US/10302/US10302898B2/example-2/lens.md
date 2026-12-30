# Camera lens, 13 elements, 34.932 mm, f/1.44

- lens: US10302898B2/example-2
- source: US10302898B2
- example: Example 2, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.932
- f_number: 1.44
- half_field_deg: 33.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Imaging lens system, imaging optical device,
and digital appliance". It has 13 elements and 4 aspheric surfaces. The focal length is 34.932 mm at
f/1.44, with a half field of 33.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 221.544 | 1.6 | 1.6529 / 59.6 | element 1 |
| 2 | 32.653 | 21.39 | air |  |
| 3 | -34.104 | 1.6 | 1.7588 / 27 | element 2 |
| 4 | 53.881 | 11.59 | 1.7511 / 51.4 | element 3 |
| 5 | -53.881 | 0.3 | air |  |
| 6 | 147.171 | 9.18 | 1.9289 / 22.1 | element 4 |
| 7 | -78.012 | 0.3 | air |  |
| 8 | 46.737 | 8.63 | 1.7394 / 53.1 | element 5 |
| 9 | -368.586 | 0.74 | air |  |
| 10 | -171.223 | 1.6 | 1.6696 / 32.3 | element 6 |
| 11 | 124.596 | 0.96 | air |  |
| 12 | 121.789 | 1.6 | 1.7349 / 28.1 | element 7 |
| 13 | 62.688 | 6.3 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 39.716 | 1.6 | 1.9111 / 22.4 | element 8 |
| 16 | 29.065 | 15.84 | air |  |
| 17 | 28.855 | 4.5 | 1.7292 / 54.7 | element 9 |
| 18 | 63.221 | 4.39 | air |  |
| 19 | -174.397 | 1.3 | 1.8026 / 25.3 | element 10 |
| 20 | 51.077 | 4.77 | air |  |
| 21 | 123.402 | 6 | 1.7308 / 40.5 | element 11, asphere |
| 22 | -49.612 | 3.48 | air | asphere |
| 23 | 160.144 | 6.73 | 1.8074 / 40.4 | element 12, asphere |
| 24 | -48.801 | 0.5 | air | asphere |
| 25 | -56.892 | 1.6 | 1.93 / 22 | element 13 |
| 26 | infinity | 23.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -6.85594E-06 | -2.49441E-08 | 0 | 0 |
| 22 | 0 | -1.0229E-06 | -3.37115E-08 | 5.56685E-11 | -9.31598E-14 |
| 23 | 0 | -1.91502E-06 | -1.26646E-08 | 2.95197E-11 | -3.66394E-14 |
| 24 | 0 | -6.33167E-07 | -3.88608E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.932 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.52 | mm | 0.0941 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it.
