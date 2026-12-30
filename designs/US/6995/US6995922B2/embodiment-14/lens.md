# Zoom lens, 9 elements, 4.6054 to 11.8989 mm, f/2.8829 to 4.4948

- lens: US6995922B2/embodiment-14
- source: US6995922B2
- example: Numerical data 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6054 to 11.8989
- f_number: 2.8829 to 4.4948
- half_field_deg: 31.9 to 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 7 aspheric surfaces. The focal length is 4.6054 to 11.8989
mm at f/2.8829 to 4.4948, with a half field of 31.9 to 12.4 degrees. The table gives 3 positions.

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
| 1 | 4.60543 | 2.8829 | 31.9 | 0.99784 | 6.19915 | 5.72406 | 1.23607 | 1.19738 | 0.89973 |
| 2 | 7.3997 | 3.622 | 19.5 | 3.64375 | 3.55363 | 3.31931 | 3.63698 | 1.20041 | 0.89967 |
| 3 | 11.89888 | 4.4948 | 12.4 | 6.29756 | 0.89936 | 0.99818 | 5.9601 | 1.19936 | 0.89973 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.3126 | 7.2 | 1.84666 / 23.78 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 7.9075 | 2.4 | 1.8061 / 40.92 | asphere |
| 4 | -32.3622 | d4 | air |  |
| 5 | -16.8551 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 5.1593 | 0.6 | air | asphere |
| 7 | 6.9778 | 1.4 | 1.84666 / 23.78 |  |
| 8 | 22.3055 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 9.0856 | 5.2004 | 1.6935 / 53.21 | asphere |
| 11 | -7.1858 | 0.15 | air | asphere |
| 12 | 13.5232 | 2.7985 | 1.51742 / 52.43 |  |
| 13 | -7.1597 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 4.5074 | d14 | air |  |
| 15 | 6.5896 | 2.1 | 1.48749 / 70.23 |  |
| 16 | 58.8701 | d16 | air |  |
| 17 | 11.5451 | 1.6 | 1.58423 / 30.49 | asphere |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.296E-03 | -4.0755E-05 | 8.4958E-07 | 0 |
| 3 | 0 | -9.7715E-04 | 7.4325E-06 | -8.0802E-08 | 0 |
| 5 | 0 | -9.8384E-04 | 1.0716E-04 | -5.0787E-06 | 0 |
| 6 | 0 | -1.72E-03 | 1.5306E-04 | -1.1671E-05 | 0 |
| 10 | 0 | -8.2826E-04 | -2.0132E-05 | -2.8436E-06 | 0 |
| 11 | 0 | 2.8435E-04 | -3.2184E-05 | -1.5285E-07 | 0 |
| 17 | 0 | 1.6601E-04 | -1.5929E-05 | -1.2658E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.60543 | mm | 0.0184 | printed | zoom data of numerical data 14 in text.md |
| f_2 | focal length | position 2 | 7.3997 | mm | 0.0296 | printed | zoom data of numerical data 14 in text.md |
| f_3 | focal length | position 3 | 11.89888 | mm | 0.0476 | printed | zoom data of numerical data 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The Abbe number of the filter is printed 640.14 and read as 64.14.
- The table was read by an AI from the text of the patent and traced before it was taken.
