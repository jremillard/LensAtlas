# Zoom lens, 15 elements, 4.41 to 6.46 mm, f/3.6 to 4.08

- lens: US10073254B2/embodiment-5
- source: US10073254B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.41 to 6.46
- f_number: 3.6 to 4.08
- half_field_deg: 36.44 to 29.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 6 aspheric surfaces. The focal length is 4.41 to 6.46 mm
at f/3.6 to 4.08, with a half field of 36.44 to 29.93 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d21 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 3.6 | 36.44 | 0.43 | 29.11 | 1.85 | 1.45 | 7.16 |
| 2 | 11.26 | 4.77 | 18.99 | 9.05 | 14.64 | 2.56 | 3.85 | 13.69 |
| 3 | 198.88 | 8.14 | 1.12 | 34.67 | 0.92 | 5.38 | 24.79 | 1.89 |
| 4 | 87.32 | 5.72 | 2.54 | 31.92 | 2.54 | 5.92 | 8.18 | 17.61 |
| 5 | 6.46 | 4.08 | 29.93 | 2.81 | 21.43 | 2.16 | 2.25 | 9.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.683 | 0.9 | 1.91082 / 35.3 | element 1 |
| 2 | 27.82 | 4.1 | 1.497 / 81.5 | element 2 |
| 3 | -427.985 | 0.05 | air |  |
| 4 | 27.918 | 3.35 | 1.59282 / 68.6 | element 3 |
| 5 | 220.238 | d5 | air |  |
| 6 | 219.052 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 6.067 | 3.39 | air |  |
| 8 | -20.588 | 0.35 | 1.804 / 46.6 | element 5 |
| 9 | 20.588 | 0.05 | air |  |
| 10 | 12.227 | 1.68 | 1.92286 / 18.9 | element 6 |
| 11 | 108.527 | d11 | air |  |
| 12 | infinity | -0.6 | air |  |
| 13 | 7.162 | 1.97 | 1.4971 / 81.6 | element 7, asphere |
| 14 | 64.492 | 1.34 | air | asphere |
| 15 | infinity | 0.76 | air | stop |
| 16 | 7.739 | 1 | 1.48749 / 70.2 | element 8 |
| 17 | 10.782 | 0.3 | 1.91082 / 35.3 | element 9 |
| 18 | 5.444 | 0.35 | air |  |
| 19 | 7.157 | 1.8 | 1.4971 / 81.6 | element 10, asphere |
| 20 | -83.211 | 0.1 | air | asphere |
| 21 | infinity | d21 | air |  |
| 22 | -16.305 | 0.4 | 1.48749 / 70.2 | element 11, asphere |
| 23 | 5.682 | 0.95 | 1.51742 / 52.4 | element 12 |
| 24 | 17.674 | d24 | air |  |
| 25 | 15.602 | 3.5 | 1.5316 / 55.8 | element 13, asphere |
| 26 | -13.129 | 0.05 | air |  |
| 27 | -14.429 | 0.5 | 1.95906 / 17.5 | element 14 |
| 28 | -20.516 | d28 | air |  |
| 29 | -52.084 | 1 | 1.51633 / 64.1 | element 15 |
| 30 | -26.106 | 0.46 | air |  |
| 31 | infinity | 1 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.0112221 | -4.17324E-04 | 1.59616E-05 | -8.97615E-07 |
| 14 | 0 | -4.92637E-04 | 4.80553E-05 | -2.14142E-06 |
| 19 | 0 | -5.80059E-04 | 1.06463E-04 | -3.51172E-06 |
| 20 | 0 | -1.57166E-04 | 5.62715E-05 | 0 |
| 22 | 0 | -1.43529E-04 | 2.04449E-05 | -5.42712E-07 |
| 25 | -1.25514 | -5.23205E-06 | -5.03992E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.26 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 198.88 | mm | 0.796 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.12 | mm | 0.0994 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 87.32 | mm | 0.349 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.12 | mm | 0.0437 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 6.46 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_1` (calculated 2.11101): printed BF 2.12 against 2.111 from the rounded
  table (0.4%); the other four positions agree.
