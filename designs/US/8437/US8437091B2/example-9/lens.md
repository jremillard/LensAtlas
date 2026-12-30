# Wide-angle lens, 3 elements, 0.49 mm, f/4

- lens: US8437091B2/example-9
- source: US8437091B2
- example: Example 9, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.49
- f_number: 4
- half_field_deg: 63.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide viewing angle optical lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.49 mm at f/4, with a
half field of 63.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 4 (focal length divided by entrance pupil diameter).
- Half field: 63.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.341590 | 0.265 | 1.583 / 30.2 | element 1, asphere |
| 2 | 0.146090 | 0.654 | air | asphere |
| 3 | 0.853560 | 0.397 | 1.634 / 23.8 | element 2, asphere |
| 4 | -0.980350 | 0.056 | air | asphere |
| 5 | infinity | 0.115 | air | stop |
| 6 | -1.472900 | 0.463 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.398480 | 0.2 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.01406 | -1.83394E+00 | 6.30877E-01 | 5.6459E-01 | -3.25075E-01 |
| 2 | -2.55442 | 1.43979E+01 | -8.4692E+01 | 9.95818E+01 | 2.37775E+02 |
| 3 | -2.55535 | -1.01493E-01 | -3.36028E+01 | 3.64894E+02 | -1.76215E+03 |
| 4 | -2 | -1.38393E+00 | -3.73923E+00 | 2.69847E+01 | -5.89204E+01 |
| 6 | -2 | -6.68776E+00 | 2.10508E+02 | -1.03003E+04 | 1.11129E+05 |
| 7 | -1.768295 | 0 | 2.02411E+01 | -1.6542E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.49 | mm | 0.00663 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
