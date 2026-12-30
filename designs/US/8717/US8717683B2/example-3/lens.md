# Zoom lens, 10 elements, 5.07 to 17.5 mm, f/3.6 to 5.7

- lens: US8717683B2/example-3
- source: US8717683B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.5
- f_number: 3.6 to 5.7
- half_field_deg: 40.6 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having optical path
reflecting zoom lens". It has 10 elements and 8 aspheric surfaces. The focal length is 5.07 to 17.5
mm at f/3.6 to 5.7, with a half field of 40.6 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.6 | 40.6 | 0.6 | 7.0529 | 6.88865 | 2.78614 | 4.07164 |
| 2 | 8.78 | 4.8 | 23.3 | 3.36253 | 4.28987 | 4.00794 | 6.27688 | 3.46222 |
| 3 | 17.5 | 5.7 | 12.2 | 6.65076 | 1 | 0.6 | 10.65344 | 2.49522 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.058 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 9.8 | 2 | air |  |
| 3 | infinity | 7.8 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 16.913 | 2.5918 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -14.0938 | d6 | air | asphere |
| 7 | -16.3299 | 0.7 | 1.77377 / 47.17 | element 3, asphere |
| 8 | 13.9182 | 0.5637 | air | asphere |
| 9 | -45.156 | 1.7 | 1.92286 / 20.88 | element 4 |
| 10 | -9.7361 | 0.8923 | 1.883 / 40.76 | element 5 |
| 11 | -61.2033 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.922 | 1.9956 | 1.58313 / 59.38 | element 6, asphere |
| 14 | -39.4331 | 0.2 | air | asphere |
| 15 | 8.5926 | 2.5 | 1.497 / 81.54 | element 7 |
| 16 | -20.3394 | 0.2 | air |  |
| 17 | 8.7662 | 1.2 | 1.51742 / 52.43 | element 8 |
| 18 | 36.4003 | 0.5781 | 2.00069 / 25.46 | element 9 |
| 19 | 3.9484 | d19 | air |  |
| 20 | -42.8587 | 2 | 1.5311 / 55.91 | element 10, asphere |
| 21 | -8.0127 | d21 | air | asphere |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.0255E-05 | -2.9963E-06 | 1.567E-07 | -3.2823E-09 |
| 6 | 0 | 1.3596E-04 | -3.2171E-06 | 1.5396E-07 | -3.1268E-09 |
| 7 | 0 | -3.3996E-04 | 1.0901E-05 | -6.3662E-07 | 2.9087E-08 |
| 8 | 0 | -6.1175E-04 | 1.813E-05 | -2.4649E-06 | 1.2234E-07 |
| 13 | 0 | -1.4085E-04 | -6.0043E-06 | 3.8385E-07 | -1.4605E-08 |
| 14 | 0 | 5.0254E-04 | -1.7048E-06 | 3.0575E-07 | -1.2763E-08 |
| 20 | -51.0253 | 1.3159E-04 | 3.9588E-05 | -3.9795E-06 | 0 |
| 21 | 0 | 6.0395E-04 | 2.9117E-05 | -3.8238E-06 | 2.3728E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.78 | mm | 0.0351 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
