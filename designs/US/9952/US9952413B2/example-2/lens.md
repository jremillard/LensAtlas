# Wide-angle lens, 7 elements, 2.43 mm, f/2.3

- lens: US9952413B2/example-2
- source: US9952413B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.3
- half_field_deg: 55.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 8 aspheric surfaces. The focal length is 2.43 mm at f/2.3, with a half field of
55.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1022 | 1.5 | 1.61997 / 63.88 | element 1 |
| 2 | 7.4563 | 2.1735 | air |  |
| 3 | 5.5404 | 1.0463 | 1.61921 / 63.85 | element 2, asphere |
| 4 | 1.7907 | 2.5 | air | asphere |
| 5 | 7.7347 | 2 | 1.9165 / 31.6 | element 3 |
| 6 | -189.9696 | 2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | -6.5868 | 1.2519 | 1.92286 / 20.88 | element 4, asphere |
| 9 | -12.3956 | 0.2 | air | asphere |
| 10 | 10.1612 | 2.0954 | 1.61997 / 63.88 | element 5 |
| 11 | -4.4145 | 0.2 | air |  |
| 12 | 11.8191 | 2.5 | 1.61881 / 63.85 | element 6, asphere |
| 13 | -3.7573 | 0.2 | air | asphere |
| 14 | -4.0515 | 1.0024 | 2.00178 / 19.32 | element 7, asphere |
| 15 | -9.1811 | 3.0005 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -5.6145543 | -7.4634167E-04 | -2.4869841E-04 | -1.7706157E-05 | 4.2582511E-06 | 1.0665174E-06 | -9.4050709E-09 | -2.4720832E-08 |
| 4 | -1.037175925 | -1.3125381E-03 | -2.8345217E-05 | -1.0895763E-05 | -8.4760057E-06 | -1.9236327E-06 | -8.8849883E-08 | -2.579601E-08 |
| 8 | 9.000001 | 1.5608788E-04 | -3.5650904E-05 | -8.713267E-05 | 1.9605122E-04 | 6.8776306E-05 | -4.3107223E-05 | 3.3119614E-05 |
| 9 | 6.750176 | 3.3712198E-05 | 2.0487424E-04 | 1.3698982E-04 | 7.1793553E-05 | 1.9956746E-05 | 2.9429085E-05 | 1.0864481E-05 |
| 12 | -10.9899059 | -6.8336793E-05 | -8.8698181E-05 | 1.4974775E-05 | 1.0128634E-05 | 2.7992643E-06 | 7.5929525E-07 | 1.7353081E-07 |
| 13 | -1.89147878 | 1.0286327E-04 | 5.2001098E-04 | 1.3298815E-04 | -1.5212331E-05 | -7.9922531E-06 | -1.2429596E-07 | 1.7958759E-07 |
| 14 | -0.49754623 | 1.6129016E-03 | 1.5710523E-04 | 5.9409212E-05 | 1.3701715E-05 | 3.9505773E-06 | -5.3906044E-07 | -1.5425452E-07 |
| 15 | 4.0260469 | 2.0290316E-03 | 6.6763621E-04 | 8.9227159E-05 | -6.2309009E-06 | -7.9813698E-06 | 4.472129E-06 | 1.0356941E-06 |

| surface | A10 |
|---|---|
| 3 | 1.1276763E-09 |
| 4 | -3.8820092E-09 |
| 8 | 1.1038578E-04 |
| 9 | 4.5356657E-06 |
| 12 | 7.1880955E-08 |
| 13 | 1.0715447E-08 |
| 14 | -8.8536471E-08 |
| 15 | 7.4431124E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
