# Zoom lens, 6 elements, 4.50866 to 12.89766 mm, f/2.6317 to 4.5398

- lens: US6809879B2/example-6
- source: US6809879B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.50866 to 12.89766
- f_number: 2.6317 to 4.5398
- half_field_deg: 33.2 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 4.50866 to 12.89766 mm at
f/2.6317 to 4.5398, with a half field of 33.2 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.50866 | 2.6317 | 33.2 | 12.61998 | 2.53628 | 1.4 |
| 2 | 8.69009 | 3.7132 | 18.3 | 5.18238 | 9.22459 | 0.06458 |
| 3 | 12.89766 | 4.5398 | 12.5 | 1.5 | 13.39784 | 0.98584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1222.6993 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 5.1102 | 2.3 | air | asphere |
| 3 | 8.6156 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 15.1617 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 3.6484 | 2.4 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 14 | 0.5 | 1.76182 / 26.52 | element 4 |
| 8 | 2.9849 | 0.4 | air |  |
| 9 | 9.5353 | 1.3 | 1.6968 / 55.53 | element 5 |
| 10 | -23.1679 | d10 | air |  |
| 11 | 162.2932 | 1.8 | 1.48749 / 70.23 | element 6 |
| 12 | -9.4592 | d12 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.211 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.1769E-04 | -1.371E-05 | -1.1507E-06 |
| 6 | 0 | -1.095E-03 | -1.0073E-05 | -9.4151E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50866 | mm | 0.018 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.69009 | mm | 0.0348 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 12.89766 | mm | 0.0516 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.211 | mm | 0.05 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.211 | mm | 0.05 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.211 | mm | 0.05 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
