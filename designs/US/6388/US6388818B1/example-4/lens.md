# Zoom lens, 12 elements, 1 to 30.33 mm, f/1.65 to 3.92

- lens: US6388818B1/example-4
- source: US6388818B1
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 30.33
- f_number: 1.65 to 3.92
- half_field_deg: 31.5 to 1.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 30.33 mm at f/1.65 to
3.92, with a half field of 31.5 to 1.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.5 | 0.27 | 9.82 | 4.43 | 2.210661 |
| 2 | 11.38 | not given | not given | 8.28 | 1.82 | 1.97 | 4.678016 |
| 3 | 30.33 | 3.92 | 1.15 | 9.8 | 0.3 | 4.2 | 2.466976 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.442 | 0.44 | 1.84666 / 23.8 | element 1 |
| 2 | 8.771 | 1.5 | 1.622992 / 58.2 | element 2 |
| 3 | -294.493 | 0.05 | air |  |
| 4 | 9.353 | 0.82 | 1.882997 / 40.8 | element 3 |
| 5 | 25.754 | d5 | air |  |
| 6 | 4.404 | 0.2 | 1.882997 / 40.8 | element 4 |
| 7 | 1.611 | 0.97 | air |  |
| 8 | -4.79 | 0.17 | 1.693501 / 53.2 | element 5 |
| 9 | 4.417 | 0.2 | air |  |
| 10 | 3.184 | 0.65 | 1.84666 / 23.8 | element 6 |
| 11 | -9.528 | 0.09 | air |  |
| 12 | -6.009 | 0.17 | 1.834 / 37.2 | element 7 |
| 13 | 9.338 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 9.821 | 0.8 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -6.586 | 0.05 | air |  |
| 17 | 9.002 | 0.62 | 1.603112 / 60.6 | element 9 |
| 18 | -8.607 | 0.14 | air |  |
| 19 | -4.676 | 0.2 | 1.834807 / 42.7 | element 10 |
| 20 | 58.562 | d20 | air |  |
| 21 | 4.099 | 0.17 | 1.805181 / 25.4 | element 11 |
| 22 | 2.343 | 1 | 1.583126 / 59.4 | element 12 |
| 23 | -6.259 | 1.15 | air | asphere |
| 24 | infinity | 0.87 | 1.51633 / 64.2 | plane plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 2.04144 | 6.86749E-04 | 1.5791E-04 | -9.88649E-06 | 2.44554E-06 |
| 23 | -6.24623 | -7.61255E-04 | 2.48918E-05 | 8.22867E-05 | -6.94856E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.16 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 11.38 | mm | 0.16 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 30.33 | mm | 0.16 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the table are 0.9996, 11.394 and 30.184, the last 0.5 % shorter than printed.
  The distance from surface 20 to the image stays the same within 0.03 at the three positions, so
  the spaces are right.
- The lengths are printed for a wide-angle focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
