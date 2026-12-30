# Camera lens, 7 elements, 51.065 mm, f/4.25

- lens: US11796764B2/table-3
- source: US11796764B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.065
- f_number: 4.25
- half_field_deg: 12.305
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Camera module with telephoto
imaging including three lenses of +-+, four lenses of +--+, or five lenses of +-+-+ or +--+-
refractive powers". It has 7 elements and 10 aspheric surfaces. The focal length is 51.065 mm at
f/4.25, with a half field of 12.305 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 4.25 (focal length divided by entrance pupil diameter).
- Half field: 12.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 6 | 1.723 / 29.5 | element 1 |
| 3 | infinity | 6 | 1.723 / 29.5 | element 2 |
| 4 | infinity | 2.35 | air |  |
| 5 | 15.241 | 5.931 | 1.537 / 55.7 | element 3, asphere |
| 6 | -38.195 | 0.107 | air | asphere |
| 7 | -275.860 | 3.171 | 1.621 / 26.0 | element 4, asphere |
| 8 | 12.034 | 3.575 | air | asphere |
| 9 | 13.354 | 3.565 | 1.679 / 19.2 | element 5, asphere |
| 10 | 47.598 | 0.196 | air | asphere |
| 11 | 39.104 | 1.215 | 1.621 / 26.0 | element 6, asphere |
| 12 | 9.411 | 2.004 | air | asphere |
| 13 | 27.689 | 1.387 | 1.547 / 56.1 | element 7, asphere |
| 14 | -93.536 | 12.377 | air | asphere |
| 15 | infinity | 0 | air | second prism (see the notes) |
| 16 | infinity | 6 | air | second prism, in air |
| 17 | infinity | 6 | air | second prism, in air |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 20 | infinity | 4.807 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.68799 | 9.627E-06 | -1.7468E-08 | -1.652E-10 | -1.688E-12 | -5.2923E-14 | 1.0439E-16 | -2.8467E-18 | -7.0831E-20 | -6.9794E-22 |
| 6 | -2.2876 | 2.7802E-05 | -7.5743E-08 | -6.5689E-10 | -7.3886E-12 | -8.09E-14 | -1.4484E-15 | -1.116E-17 | -7.4169E-20 | 2.4791E-21 |
| 7 | 0 | -5.4103E-05 | 4.9106E-07 | -1.029E-09 | -6.8884E-12 | -2.0355E-13 | -1.7165E-15 | -7.3942E-18 | 7.8341E-20 | 5.5891E-21 |
| 8 | 0.074584 | -1.1985E-04 | 1.1151E-07 | -4.66E-09 | 9.5882E-11 | -5.5095E-13 | -1.2476E-14 | 9.7509E-18 | 2.0635E-19 | -2.8543E-20 |
| 9 | 0.057621 | -1.0236E-04 | 7.8608E-07 | -3.2835E-09 | -3.6256E-11 | 1.0988E-12 | 1.0762E-15 | -1.4803E-16 | -1.4338E-17 | 2.5985E-19 |
| 10 | -3.4563 | -1.1099E-04 | 1.2701E-06 | -1.0214E-08 | -1.7372E-12 | -1.2184E-12 | -9.8283E-14 | -2.1098E-15 | -1.0978E-17 | -7.756E-19 |
| 11 | 3.2996 | -9.7802E-05 | -2.4226E-07 | 1.5121E-08 | -4.4001E-10 | -8.28E-13 | -1.5038E-13 | -2.6748E-15 | 3.9932E-18 | 9.5909E-19 |
| 12 | -0.091303 | -2.2065E-04 | 1.4331E-06 | 4.7237E-08 | 7.8577E-10 | -4.498E-11 | 4.8752E-14 | 8.6133E-15 | 2.4805E-16 | 2.3507E-18 |
| 13 | -0.79544 | -1.9865E-04 | 7.7968E-07 | 3.0609E-08 | 3.6042E-10 | 1.3433E-12 | -1.9917E-13 | -1.2735E-14 | -2.841E-16 | -1.2624E-17 |
| 14 | 1.037 | -1.3835E-04 | -6.9113E-07 | 2.3485E-09 | 5.4307E-11 | -6.8154E-12 | -8.8829E-13 | 1.5709E-15 | 9.4151E-17 | 1.2443E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.065 | mm | 0.204 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 1.723 / 29.5 for the second prism (surfaces 16 and 17). With glass there the rays
  meet 9.81 behind the last surface instead of the printed 4.807; with air they meet within 0.04 of
  the printed place, in both examples. The printed total length and back focal length hold the
  printed distances. So the path in the second prism is given here as air, like for a mirror.
