# Zoom lens, 13 elements, 28.8 to 194 mm, f/4.1 to 9.2

- lens: US5111338A/example-6
- source: US5111338A
- example: Example 6 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 4.1 to 9.2
- half_field_deg: 36.9 to 6.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom Lens". It has 13 elements with spherical
surfaces only. The focal length is 28.8 to 194 mm at f/4.1 to 9.2, with a half field of 36.9 to 6.35
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 36.9 | 43.1 | 2.96 | 6.65 | 7.002904 |
| 2 | 91.69 | not given | not given | 10.32 | 4.78 | 1.41 | 43.99045 |
| 3 | 194 | 9.2 | 6.35 | 0.94 | 1.8 | 3.73 | 94.99428 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -555.76 | 1.47 | 1.804 / 46.6 | element 1 |
| 2 | 26.88 | 3.2 | air |  |
| 3 | 29.16 | 4.2 | 1.80518 / 25.4 | element 2 |
| 4 | 50.39 | d4 | air |  |
| 5 | 34.65 | 4.04 | 1.48749 / 70.2 | element 3 |
| 6 | -180.3 | 0.07 | air |  |
| 7 | 18.38 | 5.26 | 1.48749 / 70.2 | element 4 |
| 8 | 89.22 | 0.07 | air |  |
| 9 | 19.87 | 3.68 | 1.51633 / 64.1 | element 5 |
| 10 | 52.82 | 2.38 | air |  |
| 11 | infinity | 0.92 | air | stop |
| 12 | -145.45 | 1.11 | 2.02244 / 29.1 | element 6 |
| 13 | 15.36 | 1.1 | air |  |
| 14 | 23.41 | 2.3 | 1.51454 / 54.7 | element 7 |
| 15 | 121.66 | d15 | air |  |
| 16 | 117.94 | 2.58 | 1.58144 / 40.8 | element 8 |
| 17 | -30.58 | 1.17 | air |  |
| 18 | -39.14 | 0.67 | 1.7725 / 49.6 | element 9 |
| 19 | 74.29 | 0.13 | air |  |
| 20 | 51.54 | 2.35 | 1.58144 / 40.8 | element 10 |
| 21 | -74.41 | d21 | air |  |
| 22 | 41.01 | 4.13 | 1.72825 / 28.5 | element 11 |
| 23 | -87.39 | 2.94 | air |  |
| 24 | -22.38 | 1.07 | 1.71299 / 53.8 | element 12 |
| 25 | -257.2 | 1.92 | air |  |
| 26 | -44.1 | 1.34 | 1.6968 / 55.5 | element 13 |
| 27 | -739.08 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 91.69 | mm | 0.367 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | Example 6 in text.md |
| f_g1 | focal length, surfaces 1 to 4 |  | -53.71 | mm | 0.2148 | printed | lens table of Example 6 in text.md |
| f_g2 | focal length, surfaces 5 to 15 |  | 38.79 | mm | 0.1552 | printed | lens table of Example 6 in text.md |
| f_g3 | focal length, surfaces 22 to 27 |  | -76.84 | mm | 0.3074 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 7 is 18.38, the patent
  text has 18.88. With this number the printed focal lengths, the printed shortest back focus (0.243
  of the focal length) and the printed focal length of the second group follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
