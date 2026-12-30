# Zoom lens, 8 elements, 6.62 to 32.09 mm, f/3.83 to 6

- lens: US8049970B2/example-7
- source: US8049970B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 32.09
- f_number: 3.83 to 6
- half_field_deg: 31.34 to 6.765
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.62 to
32.09 mm at f/3.83 to 6, with a half field of 31.34 to 6.765 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.83 | 31.34 | 0.88 | 13.63 | 4.27 | 3.21 |
| 2 | 14.37 | 5.11 | 14.825 | 5.76 | 6.8 | 9.62 | 3.14 |
| 3 | 32.09 | 6 | 6.765 | 12.75 | 1.53 | 13.3 | 2.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.457 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 14.154 | 0.4 | air |  |
| 3 | 15.271 | 3 | 1.7725 / 49.6 | element 2 |
| 4 | -215.758 | d4 | air |  |
| 5 | -23.097 | 1 | 1.80495 / 40.9 | element 3, asphere |
| 6 | 5.348 | 1.4 | air | asphere |
| 7 | 8.58 | 2 | 1.92286 / 18.9 | element 4 |
| 8 | 18.871 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.766 | 2.45 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -10.882 | 0.1 | air | asphere |
| 12 | 15.328 | 1.44 | 1.6968 / 55.53 | element 6 |
| 13 | -15.328 | 1.22 | 1.68893 / 31.07 | element 7 |
| 14 | 4.089 | d14 | air |  |
| 15 | 14.324 | 2.6 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -27.378 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.089 | 1.80967E-04 | -1.6228E-07 | 3.96691E-08 | -7.98836E-10 |
| 6 | -0.296 | -1.8411E-04 | 1.36361E-07 | 1.68053E-07 | -1.07186E-09 |
| 10 | -1.073 | -9.79726E-05 | 1.50579E-06 | 0 | 0 |
| 11 | 7.693 | 1.32858E-03 | 3.01907E-05 | 2.1665E-08 | 6.5441E-11 |
| 15 | -0.001 | 4.02883E-05 | 5.91976E-06 | -1.61602E-07 | 2.12392E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 14.37 | mm | 0.0575 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 32.09 | mm | 0.128 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 and A10: the text prints four values for the five aspheric surfaces and does not show which one
  is blank. They are taken for surfaces 5, 6, 11 and 15. The image is about equally sharp with other
  choices.
