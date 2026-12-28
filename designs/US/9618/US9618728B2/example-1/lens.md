# Camera lens, 13 elements, 49.81 mm, f/2.87

- lens: US9618728B2/example-1
- source: US9618728B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.81
- f_number: 2.87
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 49.81 mm at f/2.87, with a half field
of 16.1 degrees.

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
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.1189 | 1.25 | 1.80809 / 22.76 | element 1 |
| 2 | 23.5133 | 5.91 | 1.497 / 81.54 | element 2 |
| 3 | -58.0868 | 0.1 | air |  |
| 4 | 25.493 | 4 | 1.80139 / 45.45 | element 3, asphere |
| 5 | -145.8843 | 1.6 | air |  |
| 6 | -77.6983 | 1.1 | 1.83441 / 37.28 | element 4 |
| 7 | 20 | 2.44 | air | asphere |
| 8 | -65.9381 | 0.94 | 1.5168 / 64.2 | element 5 |
| 9 | 23.2572 | 2.3 | 2.00272 / 19.32 | element 6 |
| 10 | 47.9624 | 9 | air |  |
| 11 | 57.117 | 3.15 | 2.00069 / 25.46 | element 7 |
| 12 | -96.5771 | 2.87 | air |  |
| 13 | infinity | 15.88 | air | stop |
| 14 | -146.7867 | 2.1 | 2.001 / 29.13 | element 8 |
| 15 | -50.5656 | 0.1 | air |  |
| 16 | 56.0377 | 3.83 | 1.72916 / 54.68 | element 9 |
| 17 | -20.0128 | 0.95 | 1.84666 / 23.78 | element 10 |
| 18 | 33.3059 | 1.5 | air |  |
| 19 | 46.0122 | 3.07 | 2.001 / 29.13 | element 11 |
| 20 | -76.7327 | 1.7 | air |  |
| 21 | -58.4742 | 1 | 1.90366 / 31.32 | element 12 |
| 22 | 26.8039 | 1.67 | air |  |
| 23 | 29.1424 | 3.3 | 1.7725 / 49.6 | element 13 |
| 24 | 227.3277 | 1 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | 23.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.222343 | -3.6035405E-05 | 8.7742647E-06 | -3.1504332E-06 | 3.0714624E-07 | -1.6353093E-09 | -1.7391527E-09 | -3.2922576E-11 |
| 7 | -0.42305046 | -7.2961393E-05 | 3.1230355E-05 | -6.5467676E-06 | 4.0588512E-07 | 4.1153931E-08 | -5.5366383E-09 | 1.49429E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | 1.9638437E-12 | 3.0961977E-12 | -4.6419074E-14 | -3.1708403E-14 | -1.8644455E-15 | 5.6612429E-16 | -2.3833709E-17 |
| 7 | -8.4960165E-11 | 1.5208835E-11 | -7.0633849E-13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.81 | mm | 0.199 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
