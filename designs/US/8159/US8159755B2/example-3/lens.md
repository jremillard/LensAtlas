# Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8159755B2/example-3
- source: US8159755B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 43.885 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 8 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 43.885 to 8.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 43.885 | 16.26 | 3.56 | 1.91 |
| 2 | 10.57 | 5.18 | 19.615 | 4.88 | 8.19 | 2.72 |
| 3 | 23.06 | 6 | 8.99 | 0.15 | 20.43 | 2.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.617 | 0.8 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.301 | 1.48 | air | asphere |
| 3 | 9.61 | 1.71 | 2.0018 / 19.3 | element 2, asphere |
| 4 | 22.042 | d4 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | 5.145 | 2.06 | 1.85135 / 40.1 | element 3, asphere |
| 7 | 14.031 | 0.87 | 2.00069 / 25.46 | element 4 |
| 8 | 3.875 | 2.23 | 1.62263 / 58.16 | element 5 |
| 9 | -105.851 | 0.5 | air | asphere |
| 10 | infinity | d10 | air |  |
| 11 | -120 | 0.6 | 1.883 / 40.76 | element 6 |
| 12 | 20.665 | 2 | 1.7859 / 44.2 | element 7 |
| 13 | -13.109 | d13 | air |  |
| 14 | -9.8 | 0.9 | 1.5254 / 56 | element 8, asphere |
| 15 | -28.539 | 0.1 | air | asphere |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.70142E-04 | -5.24195E-06 | 1.62108E-08 | 0 | 0 |
| 2 | -2.323 | 5.0496E-04 | 3.38435E-05 | -8.47291E-07 | 1.13025E-08 | -1.90255E-10 |
| 3 | -1.594 | -5.99201E-04 | 2.5139E-05 | -2.31343E-07 | 0 | 0 |
| 4 | -1.903 | -5.19246E-04 | 1.32864E-05 | -1.75751E-07 | 0 | 0 |
| 6 | 0 | -1.84377E-04 | 5.16691E-06 | 5.70849E-08 | 0 | 0 |
| 9 | 0 | 1.82713E-03 | 7.76894E-05 | 1.4505E-05 | 0 | 0 |
| 14 | 0 | -1.75207E-03 | 6.55286E-05 | -6.75366E-06 | 3.32586E-07 | 0 |
| 15 | 0 | 1.00598E-03 | -1.95585E-04 | 6.91879E-06 | -7.38228E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.57 | mm | 0.0423 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.62049). The
  patent means something else, or the number was misread.
- **Doubtful: A4 of surface 3.** The patent prints "-5.99201E" without the exponent. This file has
  E-04: with it the rays meet, with E-03 and E-05 they do not.
