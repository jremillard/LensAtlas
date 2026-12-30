# Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.71 to 6

- lens: US7652826B2/example-2
- source: US7652826B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 22.2
- f_number: 2.71 to 6
- half_field_deg: 38.41 to 9.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens system and image pickup
apparatus using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.8 to
22.2 mm at f/2.71 to 6, with a half field of 38.41 to 9.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.71 | 38.41 | 12.16 | 6.01 | 1.3 |
| 2 | 11.5 | 3.85 | 18.775 | 4.3 | 6.06 | 5.4 |
| 3 | 22.2 | 6 | 9.82 | 0.49 | 6.06 | 13.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.597 | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 6.226 | 1.43 | air | asphere |
| 3 | 12.104 | 1.52 | 1.84666 / 23.78 | element 2 |
| 4 | -450.803 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.814 | 2.4 | 1.61772 / 49.81 | element 3, asphere |
| 7 | -10.102 | 0.5 | 2.00069 / 25.46 | element 4 |
| 8 | 28.851 | 0.25 | air |  |
| 9 | 8.468 | 2.15 | 1.51742 / 52.43 | element 5 |
| 10 | -12.126 | d10 | air | asphere |
| 11 | -3.573 | 1 | 1.618 / 63.33 | element 6 |
| 12 | -6.653 | d12 | air |  |
| 13 | infinity | 0.84 | 1.53996 / 59.45 |  |
| 14 | infinity | 0.26 | air |  |
| 15 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.75522E-04 | 1.7946E-05 | -1.93173E-06 | 4.14591E-08 |
| 6 | -0.452 | -2.82467E-05 | 1.96831E-05 | 2.0852E-07 | 0 |
| 10 | 0 | 1.06303E-03 | 3.27588E-05 | -2.57123E-06 | 2.03117E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.046 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0999 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
