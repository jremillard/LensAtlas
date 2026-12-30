# Zoom lens, 8 elements, 5.42 to 10.3 mm, f/2.9 to 3.92

- lens: US6646815B2/example-2
- source: US6646815B2
- example: Example 2, tables 3 and 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.42 to 10.3
- f_number: 2.9 to 3.92
- half_field_deg: 31.9 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 8 elements and 3 aspheric
surfaces. The focal length is 5.42 to 10.3 mm at f/2.9 to 3.92, with a half field of 31.9 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.42 | 2.9 | 31.9 | 9.0323 | 4.1301 | 1.1918 | 1.301343 |
| 2 | 8.17 | not given | not given | 4.7083 | 8.4333 | 1.0422 | 1.301905 |
| 3 | 10.3 | 3.92 | 17.7 | 1.9438 | 10.4009 | 2.1946 | 1.302172 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.04 | 1 | 1.816 / 46.6 | element 1 |
| 2 | 4.234 | 1.6 | air | asphere |
| 3 | 8.024 | 1.9 | 1.847 / 23.8 | element 2 |
| 4 | 29.05 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.949 | 1.7 | 1.806 / 40.9 | element 3, asphere |
| 7 | 164.163 | 0.2 | air |  |
| 8 | 8.546 | 1.1 | 1.773 / 49.6 | element 4 |
| 9 | -32.176 | 0.55 | 1.847 / 23.8 | element 5 |
| 10 | 4.086 | 0.95 | air |  |
| 11 | -32.17 | 1 | 1.816 / 46.6 | element 6 |
| 12 | -11.095 | d12 | air |  |
| 13 | 27.406 | 1.4 | 1.729 / 54.7 | element 7 |
| 14 | -16.346 | 0.5 | air |  |
| 15 | -21.806 | 1 | 1.497 / 56 | element 8 |
| 16 | -21.809 | d16 | air | asphere |
| 17 | infinity | 2.7 | 1.516 / 64.1 | glass block |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.9887 | 2.0003E-03 | -4.1864E-05 | 1.111E-06 | -1.7325E-08 | 0 |
| 6 | -0.36931 | -2.87E-04 | 3.5994E-05 | -2.7362E-07 | 7.0024E-07 | -6.134E-08 |
| 16 | -9.6168 | 8.0582E-05 | -7.8746E-07 | 1.197E-07 | -6.9046E-09 | -7.3177E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.42 | mm | 0.0217 | printed | Example 2, tables 3 and 4, in text.md |
| f_2 | focal length | position 2 | 8.17 | mm | 0.0327 | printed | Example 2, tables 3 and 4, in text.md |
| f_3 | focal length | position 3 | 10.3 | mm | 0.0412 | printed | Example 2, tables 3 and 4, in text.md |
| f_group1 | focal length of group 1 | surfaces 1 to 4 | -11.306 | mm | 0.034 | printed | below table 4 in text.md |
| f_group2 | focal length of group 2 | surfaces 6 to 12 | 10.385 | mm | 0.031 | printed | below table 4 in text.md |
| f_group3 | focal length of group 3 | surfaces 13 to 16 | 14.387 | mm | 0.043 | printed | below table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** aspheric terms. With the terms of surface 5 as printed the axis is not sharp
  (rays at the edge miss by 0.6 to 2.7 mm). Its term of the sixth power is the most likely one to be
  misprinted.
- The place of the stop is not in the table. The text says that S is the aperture stop, and the
  space A is 0.5 mm shorter than the space between the lenses: only with 0.5 mm added do all three
  printed focal lengths come out and the image stay at one place. So A is taken as the distance to
  the stop, and the stop is 0.5 mm in front of the second group. The surface numbers here count the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
