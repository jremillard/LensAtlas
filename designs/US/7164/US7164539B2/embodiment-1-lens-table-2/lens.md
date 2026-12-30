# Zoom lens, 6 elements, 6.25 to 17.19 mm, f/2.9 to 4.9

- lens: US7164539B2/embodiment-1-lens-table-2
- source: US7164539B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 17.19
- f_number: 2.9 to 4.9
- half_field_deg: 31.2 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 6.25 to 17.19 mm at f/2.9 to 4.9, with a half field of 31.2
to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 6.25 | 2.9 | 31.2 | 16.92 | 6.48 |
| 2 | 8.75 | not given | not given | 10.75 | 9.01 |
| 3 | 17.19 | 4.9 | 12 | 3.17 | 17.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.0733 | 1.1 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 5.9571 | 2.54 | air | asphere |
| 3 | 9.0359 | 2.26 | 1.92286 / 20.9 | element 2 |
| 4 | 14.7655 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.8956 | 3.17 | 1.717 / 47.9 | element 3 |
| 7 | -5.8956 | 0.56 | 1.68893 / 31.1 | element 4 |
| 8 | 7.9636 | 0.6 | air |  |
| 9 | 6.1999 | 1.6 | 1.50842 / 56.4 | element 5, asphere |
| 10 | 8.654 | d10 | air | asphere |
| 11 | 43.7522 | 1.7 | 1.50842 / 56.4 | element 6 |
| 12 | -24.008 | 3.77 | air |  |
| 13 | infinity | 1.05 | 1.5168 / 64.2 | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.3749884 | 5.0159342e-05 | 0.0010619328 | -0.00026998621 | -8.3456041e-06 | 9.0602175e-06 | 1.9285283e-07 | -2.8113909e-07 | 2.1932867e-08 |
| 2 | 0.0817313 | -0.00010580695 | 0.0012426657 | -0.00045354506 | 1.1998946e-05 | 8.2313079e-06 | 3.3808902e-07 | -2.0364604e-07 | -1.0298839e-08 |
| 9 | -1.3169545 |  | 0.00036962868 |  | -5.5289783e-05 |  | -8.5590972e-06 |  | -2.9548417e-08 |
| 10 | -6.8409111 |  | 0.0037110017 |  | -3.6394132e-05 |  | -6.1539337e-06 |  | -2.3096338e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 17.19 | mm | 0.0688 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The formula of the patent has 1 - K Y²/R² under the root, so its K is 1 + K of this file.
