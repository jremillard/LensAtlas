# Zoom lens, 7 elements, 5.25 to 24.91 mm, f/1.86 to 5.91

- lens: US9588322B2/example-2
- source: US9588322B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 24.91
- f_number: 1.86 to 5.91
- half_field_deg: 44.98 to 11.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method for the zoom lens". It has 7 elements and 5 aspheric surfaces. The focal length is 5.25 to
24.91 mm at f/1.86 to 5.91, with a half field of 44.98 to 11.06 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.25 | 1.86 | 44.975 | 19.0919 | 5.0278 | 2.9729 |
| 2 | 11.65 | 3.51 | 23.27 | 7.0988 | 13.9771 | 2.3943 |
| 3 | 24.91 | 5.91 | 11.06 | 1.63 | 31.0494 | 2.1507 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3585.4492 | 0.8 | 1.80139 / 45.46 | element 1 |
| 2 | 6.4743 | 3.8654 | air | asphere |
| 3 | 13.7378 | 1.55 | 2.1478 / 17.34 | element 2, asphere |
| 4 | 20.31 | d4 | air | asphere |
| 5 | infinity | 0.35 | air | stop |
| 6 | 7.9337 | 2.55 | 1.72903 / 54.04 | element 3, asphere |
| 7 | -116.7893 | 0.1 | air | asphere |
| 8 | 9.802 | 2.6 | 1.7725 / 49.62 | element 4 |
| 9 | -24.6683 | 0.6 | 2.001 / 29.14 | element 5 |
| 10 | 5.3431 | 1.0513 | air |  |
| 11 | 20.0937 | 1.9 | 1.65844 / 50.84 | element 6 |
| 12 | -27.3694 | 0.3 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 24.8104 | 2 | 1.618 / 63.34 | element 7 |
| 15 | -38.0505 | d15 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.12 |  |
| 17 | infinity | 0.3 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 19 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.7888 | 6.53608E-05 | 1.34649E-06 | -4.84488E-08 | 3.84951E-10 |
| 3 | 0 | -4.00525E-05 | -1.0744E-07 | -2.66215E-09 | 0 |
| 4 | 0 | -6.04984E-05 | 0 | 0 | 0 |
| 6 | -0.5848 | 0 | -8.34308E-08 | 0 | 0 |
| 7 | 0 | 4.49491E-05 | -4.78705E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.975 deg, position 1 | 4.3 | mm | 0.086 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.65 | mm | 0.0466 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24.91 | mm | 0.0996 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
