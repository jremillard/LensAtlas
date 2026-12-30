# Zoom lens, 8 elements, 3.99 to 18.288 mm, f/2.8 to 4.8

- lens: US7336428B2/example-2
- source: US7336428B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.99 to 18.288
- f_number: 2.8 to 4.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 3.99 to
18.288 mm at f/2.8 to 4.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.99 | 2.8 | not given | 26.74 | 5.18 | 2.52 |
| 2 | 8.545 | 3.67 | not given | 9.6 | 12.57 | 2.4 |
| 3 | 18.288 | 4.8 | not given | 1.5 | 28.03 | 2.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.807 | 1.31 | 1.7725 / 49.6 | element 1 |
| 2 | 8.809 | 2.41 | air |  |
| 3 | 18.035 | 1.39 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 7.941 | 3.1 | air | asphere |
| 5 | 15.161 | 3 | 1.84666 / 23.78 | element 3 |
| 6 | 44.116 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 12.553 | 2 | 1.7433 / 49.33 | element 4, asphere |
| 9 | -1072.915 | 0.47 | air |  |
| 10 | 14.652 | 2.88 | 1.7725 / 49.6 | element 5 |
| 11 | 116.69 | 2.58 | 1.84666 / 23.78 | element 6 |
| 12 | 7.579 | 0.66 | air |  |
| 13 | 28.801 | 1.98 | 1.48749 / 70.23 | element 7 |
| 14 | -13.779 | d14 | air |  |
| 15 | 25.196 | 3.23 | 1.497 / 81.54 | element 8, asphere |
| 16 | -20.772 | d16 | air | asphere |
| 17 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.44 | air |  |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.753 | 5.55177E-05 | 6.78542E-06 | -8.75312E-08 | 3.00839E-10 |
| 4 | -0.154 | -2.78544E-04 | 7.01729E-06 | -1.42051E-07 | -3.5935E-10 |
| 8 | -2.029 | 4.38908E-05 | -2.45433E-07 | -8.67387E-09 | 4.57999E-10 |
| 15 | 26.077 | -4.19155E-04 | 3.06327E-05 | -1.13473E-06 | 3.54518E-09 |
| 16 | -3.248 | -2.66612E-04 | 8.09076E-05 | -3.64091E-06 | 7.64667E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.99 | mm | 0.016 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.545 | mm | 0.0342 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 18.288 | mm | 0.0732 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
