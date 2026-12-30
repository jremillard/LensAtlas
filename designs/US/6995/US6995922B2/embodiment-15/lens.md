# Zoom lens, 9 elements, 4.1315 to 11.8991 mm, f/2.8661 to 4.479

- lens: US6995922B2/embodiment-15
- source: US6995922B2
- example: Numerical data 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1315 to 11.8991
- f_number: 2.8661 to 4.479
- half_field_deg: 35.5 to 12.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 6 aspheric surfaces. The focal length is 4.1315 to 11.8991
mm at f/2.8661 to 4.479, with a half field of 35.5 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.13146 | 2.8661 | 35.5 | 0.99807 | 6.71926 | 5.47873 | 1.2488 | 1.19661 | 0.8994 |
| 2 | 7.00121 | 3.5482 | 21.8 | 4.10376 | 3.61353 | 3.35044 | 3.36864 | 1.20061 | 0.90452 |
| 3 | 11.89909 | 4.479 | 12.6 | 6.81795 | 0.89929 | 0.99886 | 5.72664 | 1.1988 | 0.89903 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.7689 | 7.2 | 1.84666 / 23.78 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 8.8567 | 2.4 | 1.8061 / 40.92 | asphere |
| 4 | -23.1719 | d4 | air |  |
| 5 | -8.5533 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 6.2701 | 0.6 | air | asphere |
| 7 | 9.556 | 1.4 | 1.84666 / 23.78 |  |
| 8 | 413.6157 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.704 | 5.507 | 1.6935 / 53.21 | asphere |
| 11 | -8.5323 | 0.15 | air | asphere |
| 12 | 11.198 | 2.7843 | 1.51742 / 52.43 |  |
| 13 | -5.665 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 5.8327 | d14 | air |  |
| 15 | 9.2482 | 2.1 | 1.51742 / 52.43 |  |
| 16 | 78.4872 | d16 | air |  |
| 17 | 10.0989 | 1.6 | 1.58423 / 30.49 |  |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.5457E-03 | -2.1891E-05 | 4.2528E-07 | 0 |
| 3 | 0 | -7.412E-04 | 5.8864E-06 | -6.182E-08 | 0 |
| 5 | 0 | 1.4436E-03 | -2.6891E-05 | 1.0886E-07 | 0 |
| 6 | 0 | 4.3868E-04 | 1.0451E-05 | -2.6331E-06 | 0 |
| 10 | 0 | -6.4968E-04 | -1.2389E-06 | -1.7631E-06 | 0 |
| 11 | 0 | -2.9795E-05 | -7.8603E-06 | -7.1614E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.13146 | mm | 0.0165 | printed | zoom data of numerical data 15 in text.md |
| f_2 | focal length | position 2 | 7.00121 | mm | 0.028 | printed | zoom data of numerical data 15 in text.md |
| f_3 | focal length | position 3 | 11.89909 | mm | 0.0476 | printed | zoom data of numerical data 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
