# Wide-angle lens, 10 elements, 2.428 mm, f/2.31

- lens: US10168511B2/example-5
- source: US10168511B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.428
- f_number: 2.31
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.428 mm at f/2.31, with a half field
of 56 degrees.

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
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.15323 | 1.014 | 1.80001 / 28.31 | element 1 |
| 2 | 3.43523 | 0.984 | air |  |
| 3 | 33.33758 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 4.03075 | 2.704 | air | asphere |
| 5 | -10.08079 | 1.012 | 1.59282 / 68.62 | element 3 |
| 6 | 4.77602 | 0.257 | air |  |
| 7 | 5.69967 | 2.254 | 1.883 / 40.76 | element 4 |
| 8 | -8.49353 | 2.216 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 9.32705 | 0.941 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -5.96577 | 0.225 | air | asphere |
| 12 | -7.93135 | 0.563 | 1.804 / 47.6 | element 6 |
| 13 | 3.81248 | 2.115 | 1.497 / 81.54 | element 7 |
| 14 | -4.85895 | 0.225 | air |  |
| 15 | 5.95836 | 2.13 | 1.53112 / 55.3 | element 8, asphere |
| 16 | -3.89435 | 0.225 | air | asphere |
| 17 | -5.09007 | 0.563 | 1.78882 / 27.9 | element 9 |
| 18 | 5.29265 | 2.482 | 1.497 / 81.54 | element 10 |
| 19 | -5.55627 | 3.038 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.8080107E-18 | 6.1940636E-02 | -2.0070214E-02 | -3.8324614E-03 | 3.150907E-03 | 6.4109407E-05 | -2.8938967E-04 |
| 4 | -5.4606953 | 9.7622143E-04 | 6.9619613E-02 | -3.7673098E-03 | -1.6182447E-02 | 4.234896E-03 | 2.8276992E-03 | -1.3731741E-03 |
| 10 | 0 | 7.0954074E-18 | -7.4144042E-03 | -5.6122497E-03 | 4.5716195E-03 | -4.4164717E-03 | 9.7965674E-04 | 1.6154119E-03 |
| 11 | 0 | -1.9203134E-17 | -1.0606182E-02 | 8.3378697E-04 | -5.3805992E-03 | 2.344076E-03 | 4.1010516E-03 | -5.8910383E-03 |
| 15 | 0 | -9.4642841E-18 | -4.0630049E-03 | 1.7320433E-03 | 1.4498691E-04 | -2.0084169E-03 | 1.4558597E-03 | -2.2356807E-04 |
| 16 | 0 | -9.4642841E-18 | 2.6319975E-03 | -1.7413853E-03 | 5.2151849E-03 | -5.4019545E-03 | 1.8896071E-03 | 4.2665498E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 1.5148628E-05 | 1.4823242E-05 | -2.123641E-06 |
| 4 | -7.8617965E-05 | 1.1068612E-04 | -1.3417545E-05 |
| 10 | -2.4301129E-03 | 1.32316E-03 | -3.1025665E-04 |
| 11 | 2.2921142E-03 | -2.013228E-05 | -1.3323307E-04 |
| 15 | -1.6502406E-04 | 7.6237195E-05 | -9.4441661E-06 |
| 16 | -5.4356291E-04 | 1.592947E-04 | -1.6129617E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.428 | mm | 0.00971 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
