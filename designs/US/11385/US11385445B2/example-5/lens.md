# Wide-angle lens, 5 elements, 4.864 mm, f/1.6

- lens: US11385445B2/example-5
- source: US11385445B2
- example: Numerical Example 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.864
- f_number: 1.6
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Single-focus lens system and camera". It has 5 elements and 6 aspheric surfaces. The focal length
is 4.864 mm at f/1.6, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5 | 2 | 1.80998 / 40.9 | element 1, asphere |
| 2 | 2.8965 | 2.2125 | air | asphere |
| 3 | -7.4988 | 3.5 | 1.68893 / 31.1 | element 2, asphere |
| 4 | -6.6823 | 2.5415 | air | asphere |
| 5 | infinity | 1.2288 | air | stop |
| 6 | 6.4535 | 5.92 | 1.618 / 63.4 | element 3 |
| 7 | -7.6283 | 0.5249 | air |  |
| 8 | -5.6361 | 0.7 | 1.94595 / 18 | element 4 |
| 9 | -13.7732 | 0.1 | air |  |
| 10 | 8.1272 | 2.98 | 1.55332 / 71.7 | element 5, asphere |
| 11 | -64.9282 | 0 | air | asphere |
| 12 | infinity | 0.35 | air |  |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 4.4536 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.51226 | -2.28839E-03 | -3.4089E-05 | 1.3548E-06 | 2.75491E-07 | -1.32212E-08 | 1.50706E-10 | 7.58102E-13 |
| 2 | -1.88114 | 1.6289E-04 | -1.29822E-04 | -9.67276E-05 | 2.72875E-05 | -3.36511E-06 | 2.1077E-07 | -5.23405E-09 |
| 3 | 5.25768 | 2.62842E-04 | -7.40198E-05 | -9.14113E-06 | 2.3824E-06 | -3.90622E-07 | 4.71993E-08 | 5.86261E-10 |
| 4 | 0.578423 | -1.79093E-04 | -3.71561E-05 | 4.15986E-06 | -4.16228E-07 | 2.80913E-08 | 4.43208E-11 | -5.92285E-11 |
| 10 | -1.51749 | -5.3747E-04 | -2.3931E-05 | -4.98789E-07 | -1.13123E-07 | -1.32934E-08 | 2.33847E-09 | -7.45804E-11 |
| 11 | 0 | -6.77686E-06 | -4.47534E-05 | -2.24638E-07 | -2.76113E-08 | 6.32425E-09 | -3.71674E-10 | 2.01747E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8645 | mm | 0.0195 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 70 deg | 3.8234 | mm | 0.0765 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
