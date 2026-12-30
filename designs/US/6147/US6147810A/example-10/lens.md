# Zoom lens, 16 elements, 28.9 to 130.81 mm, f/3.6 to 5.75

- lens: US6147810A/example-10
- source: US6147810A
- example: Example 10 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 130.81
- f_number: 3.6 to 5.75
- half_field_deg: 36.8 to 9.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having focusing subunit in second
lens unit and optical apparatus equipped with the same". It has 16 elements and 2 aspheric surfaces.
The focal length is 28.9 to 130.81 mm at f/3.6 to 5.75, with a half field of 36.8 to 9.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d13 | d14 | d18 | d21 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.6 | 36.8 | 1 | 6.63 | 10.87 | 10.32 | 0.8 | 1.8 | 12.58 | 38.1329 |
| 2 | 56.709 | not given | not given | 12.71 | 9.38 | 8.85 | 2.5 | 2.95 | 5.43 | 6.81 | 49.01955 |
| 3 | 130.81 | 5.75 | 9.4 | 29.68 | 12.01 | 1.68 | 1.53 | 3.9 | 9.19 | 2.1 | 53.06571 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.66 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 63.983 | 8.18 | 1.622992 / 58.2 | element 2 |
| 3 | -2908.494 | 0.2 | air |  |
| 4 | 45.133 | 6.4 | 1.712995 / 53.9 | element 3 |
| 5 | 111.631 | d5 | air |  |
| 6 | 158.004 | 1.7 | 1.772499 / 49.6 | element 4, asphere |
| 7 | 24.066 | d7 | air |  |
| 8 | -121.3 | 1.1 | 1.882997 / 40.8 | element 5 |
| 9 | 20.782 | 2.83 | air |  |
| 10 | 24.864 | 3.76 | 1.84666 / 23.8 | element 6 |
| 11 | -67.923 | 0.08 | air |  |
| 12 | -63.426 | 1 | 1.882997 / 40.8 | element 7 |
| 13 | 57.613 | d13 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.39 | air | stop |
| 16 | 28.48 | 1 | 1.84666 / 23.8 | element 8 |
| 17 | 14.559 | 5.2 | 1.696797 / 55.5 | element 9 |
| 18 | -43.893 | d18 | air |  |
| 19 | 28.417 | 4.04 | 1.51633 / 64.1 | element 10 |
| 20 | -26.283 | 1 | 1.882997 / 40.8 | element 11 |
| 21 | 181.303 | d21 | air |  |
| 22 | -59.195 | 2.61 | 1.84666 / 23.8 | element 12 |
| 23 | -14.29 | 1 | 1.772499 / 49.6 | element 13 |
| 24 | 57.734 | d24 | air |  |
| 25 | 61.833 | 6.37 | 1.583126 / 59.4 | element 14 |
| 26 | -29.255 | 0.2 | air | asphere |
| 27 | 92.873 | 5.11 | 1.570989 / 50.8 | element 15 |
| 28 | -31.972 | 2.07 | air |  |
| 29 | -23.212 | 1.4 | 1.84666 / 23.8 | element 16 |
| 30 | 4315.55 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.99338E-06 | 1.68526E-10 | 0 | 0 |
| 26 | 0 | 5.05093E-06 | -2.17169E-10 | 3.36024E-11 | -1.9289E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 130.81 | mm | 0.523 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 61.48 for the middle focal length. That is the geometric mean of the two ends
  and not the focal length of the printed spaces, which is 56.71.
- Surface 14 is a movable flare cutter.
- The table was read by an AI from the text of the patent and traced before it was taken.
