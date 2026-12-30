# Zoom lens, 10 elements, 5.004 to 14.597 mm, f/3.42 to 3.99

- lens: US6985301B2/embodiment-3
- source: US6985301B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.004 to 14.597
- f_number: 3.42 to 3.99
- half_field_deg: 33.3 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 10 elements and 4 aspheric
surfaces. The focal length is 5.004 to 14.597 mm at f/3.42 to 3.99, with a half field of 33.3 to
11.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.00395 | 3.4232 | 33.3 | 12.3182 | 1.09847 | 1.3136 | 3.68833 | 2.8137 | 0.99944 |
| 2 | 8.70265 | 3.4242 | 18.4 | 6.61904 | 6.80291 | 0.90201 | 5.19173 | 1.71467 | 0.99909 |
| 3 | 14.5971 | 3.9857 | 11.5 | 0.79834 | 12.61844 | 5.31957 | 1.29887 | 1.1972 | 0.99924 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.2867 | 10.8 | 1.5254 / 56.25 | element 1, asphere |
| 2 | infinity | 0.5 | air |  |
| 3 | -138.3425 | 0.7 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 9.3244 | 2.2 | 1.84666 / 23.78 | element 3 |
| 5 | 19.9906 | d5 | air |  |
| 6 | 12.244 | 3.4909 | 1.6935 / 53.21 | element 4, asphere |
| 7 | -6.8764 | 0.7 | 1.84666 / 23.78 | element 5 |
| 8 | -13.6579 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | -15.8713 | 1.2 | 1.6935 / 53.21 | element 6 |
| 11 | -10.2172 | d11 | air |  |
| 12 | -7.4432 | 0.7 | 1.51742 / 52.43 | element 7 |
| 13 | 5.0239 | 1.4 | 1.7725 / 49.6 | element 8 |
| 14 | 13.7792 | d14 | air |  |
| 15 | 9.7921 | 0.7 | 1.84666 / 23.78 | element 9 |
| 16 | 5.5694 | 3.3 | 1.6935 / 53.21 | element 10 |
| 17 | -18.3733 | d17 | air | asphere |
| 18 | infinity | 1.2231 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.6795 | air |  |
| 20 | infinity | 0.5096 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.7457E-04 | -1.2302E-06 | 7.3582E-09 |
| 3 | 0 | -1.3553E-04 | -3.6036E-07 | 2.4619E-09 |
| 6 | 0 | -1.4252E-04 | -1.7992E-07 | 2.8885E-08 |
| 17 | 0 | 9.1963E-04 | 9.8963E-06 | 1.0206E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00395 | mm | 0.02 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.70265 | mm | 0.0348 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 14.5971 | mm | 0.0584 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
