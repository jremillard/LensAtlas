# Zoom lens, 11 elements, 25.2 to 100 mm, f/4.54 to 5.6

- lens: US5768029A/example-3
- source: US5768029A
- example: Example 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.2 to 100
- f_number: 4.54 to 5.6
- half_field_deg: 36.05 to 9.51
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a 35 mm single-lens reflex camera, 25.2 to 100 mm. The groups are
positive, negative, positive and positive; all of them move. Two surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 25.2 | 4.54 | 36.05 | 1.2 | 25.1511 | 4.2768 | 1 | 33.312 |
| 2 | 50 | 5.1 | 18.63 | 13.4747 | 10.3081 | 2.0581 | 3.2183 | 45.988 |
| 3 | 100 | 5.6 | 9.51 | 30.3865 | 1.2783 | 1 | 4.2776 | 61.636 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.6491 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 40.3467 | 4.492 | 1.72916 / 54.68 | element 2 |
| 3 | 497.0114 | d3 | air |  |
| 4 | 254.4307 | 1.2 | 1.7725 / 49.6 | element 3 |
| 5 | 18.168 | 7.248 | air |  |
| 6 | -36.0691 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 63.3487 | 0.2 | air |  |
| 8 | 41.584 | 2.734 | 1.84666 / 23.78 | element 5 |
| 9 | -120.0723 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 24.9215 | 2.86 | 1.51633 / 64.15 | element 6, asphere |
| 12 | -617.6101 | 0.2 | air |  |
| 13 | 18.9826 | 3.052 | 1.48749 / 70.21 | element 7 |
| 14 | 93.0258 | 3.146 | air |  |
| 15 | -18.9497 | 1.2 | 1.84666 / 23.78 | element 8 |
| 16 | -56.1226 | d16 | air |  |
| 17 | 31.027 | 3.756 | 1.65844 / 50.86 | element 9 |
| 18 | -29.3251 | 2.735 | air |  |
| 19 | -556.015 | 1.2 | 1.7725 / 49.6 | element 10, asphere |
| 20 | 32.938 | d20 | air |  |
| 21 | 49.0324 | 1.2 | 1.51633 / 64.15 | element 11 |
| 22 | 37.1931 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | 2.1918E-05 | -2.9023E-08 | 4.4504E-09 | -5.9894E-11 | 3.1765E-13 |
| 19 | 0 | -7.7374E-05 | -1.2648E-07 | -2.068E-09 | 2.311E-11 | -1.1142E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.2 | mm | 0.101 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 33.312 | mm | 0.1512 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.988 | mm | 0.3 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61.636 | mm | 0.6 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints A8 of surface 11 as 0.44504 x 10^-5 and A10 of surface 19 as 0.23110 x 10^-0. No
  picture forms with these. With 10^-8 and 10^-10 the lens is sharp at all three positions, and only
  then. Read that way.
- The table of spaces gives the longest focal length as 100.8, the heading as 100.0. The calculation
  gives 99.95.
- The diagonal of the picture is 34.6 mm (told in the text).
- The table was read by an AI from the text of the patent and traced before it was taken.
