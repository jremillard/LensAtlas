# Zoom lens, 11 elements, 38 to 170.4 mm, f/4.6 to 12

- lens: US6661584B2/example-5
- source: US6661584B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 170.4
- f_number: 4.6 to 12
- half_field_deg: 29.65 to 7.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 38 to 170.4 mm at f/4.6 to 12, with
a half field of 29.65 to 7.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.65 | 1.59 | 4.35 | 13.13 | 7.369289 |
| 2 | 56.1 | not given | not given | 4.77 | 4.65 | 8.94 | 19.093892 |
| 3 | 170.4 | 12 | 7.25 | 16.16 | 5.15 | 0.92 | 80.152922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.251 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -30.54 | 0.12 | air |  |
| 3 | 35.958 | 2.55 | 1.48749 / 70.2 | element 2 |
| 4 | -38.566 | d4 | air |  |
| 5 | -31.593 | 1 | 1.772499 / 49.6 | element 3 |
| 6 | 54.129 | 1.17 | air |  |
| 7 | 132.695 | 1.69 | 1.805181 / 25.4 | element 4 |
| 8 | -28.514 | 0.7 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -11.487 | 0.8 | 1.834 / 37.2 | element 5 |
| 11 | -19.13 | 1.34 | air |  |
| 12 | -43.006 | 1.82 | 1.48749 / 70.2 | element 6 |
| 13 | -14.894 | 1.74 | air |  |
| 14 | 50.573 | 0.8 | 1.84666 / 23.9 | element 7 |
| 15 | 20.423 | 3.76 | 1.583126 / 59.4 | element 8 |
| 16 | -21.193 | d16 | air | asphere |
| 17 | -43.267 | 2.8 | 1.84666 / 23.9 | element 9 |
| 18 | -18.932 | 0.3 | air |  |
| 19 | -21.381 | 1.3 | 1.772499 / 49.6 | element 10 |
| 20 | 219.988 | 4.12 | air |  |
| 21 | -17.66 | 1.45 | 1.772499 / 49.6 | element 11 |
| 22 | -102.25 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 1.13481E-05 | 1.48962E-07 | -1.12879E-09 | -1.69994E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 56.1 | mm | 0.224 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 170.4 | mm | 0.682 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
