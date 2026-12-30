# Zoom lens, 16 elements, 28.9 to 193.17 mm, f/3.58 to 5.75

- lens: US6147810A/example-8
- source: US6147810A
- example: Example 8 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 193.17
- f_number: 3.58 to 5.75
- half_field_deg: 36.8 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having focusing subunit in second
lens unit and optical apparatus equipped with the same". It has 16 elements and 2 aspheric surfaces.
The focal length is 28.9 to 193.17 mm at f/3.58 to 5.75, with a half field of 36.8 to 6.4 degrees.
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
| 1 | 28.9 | 3.58 | 36.8 | 1 | 8.27 | 11.61 | 14.49 | 0.8 | 1.8 | 12.34 | 39.77479 |
| 2 | 68.992 | not given | not given | 21.7 | 10.85 | 4.8 | 8.77 | 3.19 | 5.85 | 6.41 | 56.03591 |
| 3 | 193.17 | 5.75 | 6.4 | 42.28 | 15.61 | 1.56 | 1.46 | 0.99 | 6.89 | 2.09 | 74.2204 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.085 | 2 | 1.846659 / 23.8 | element 1 |
| 2 | 69.555 | 10.59 | 1.5924 / 68.3 | element 2 |
| 3 | -400.829 | 0.15 | air |  |
| 4 | 58.695 | 5.12 | 1.712995 / 53.8 | element 3 |
| 5 | 110.569 | d5 | air |  |
| 6 | 116.203 | 1.2 | 1.772499 / 49.6 | element 4, asphere |
| 7 | 24.948 | d7 | air |  |
| 8 | -51.434 | 1.1 | 1.834807 / 42.7 | element 5 |
| 9 | 25.95 | 0.67 | air |  |
| 10 | 25.829 | 4.42 | 1.846659 / 23.8 | element 6 |
| 11 | -52.258 | 0.28 | air |  |
| 12 | -42.033 | 1.1 | 1.834807 / 42.7 | element 7 |
| 13 | 78.563 | d13 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.3 | air | stop |
| 16 | 31.898 | 1 | 1.846659 / 23.8 | element 8 |
| 17 | 17.393 | 5.26 | 1.6393 / 44.9 | element 9 |
| 18 | -57.523 | d18 | air |  |
| 19 | 24.876 | 5.04 | 1.48749 / 70.2 | element 10 |
| 20 | -35.107 | 1 | 1.846659 / 23.8 | element 11 |
| 21 | -439.995 | d21 | air |  |
| 22 | -63.863 | 3.51 | 1.84666 / 23.8 | element 12 |
| 23 | -17.08 | 1 | 1.772499 / 49.6 | element 13 |
| 24 | 62.417 | d24 | air |  |
| 25 | 101.234 | 4.89 | 1.583126 / 59.4 | element 14 |
| 26 | -32.722 | 0.15 | air | asphere |
| 27 | -215.499 | 2.82 | 1.51633 / 64.2 | element 15 |
| 28 | -37.755 | 5.2 | air |  |
| 29 | -17.384 | 1.8 | 1.846659 / 23.8 | element 16 |
| 30 | -30.941 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.21212E-06 | -2.25771E-09 | 8.60639E-12 | -1.0553E-14 |
| 26 | 0 | -2.22453E-06 | -2.75194E-08 | 1.02088E-10 | -5.33539E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 193.17 | mm | 0.773 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 74.72 for the middle focal length. That is the geometric mean of the two ends
  and not the focal length of the printed spaces, which is 68.99.
- Surface 14 is a movable flare cutter.
- The table was read by an AI from the text of the patent and traced before it was taken.
