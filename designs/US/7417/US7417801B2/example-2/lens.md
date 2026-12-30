# Zoom lens, 11 elements, 5 to 49.83 mm, f/3.5 to 5.05

- lens: US7417801B2/example-2
- source: US7417801B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 49.83
- f_number: 3.5 to 5.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image pickup optical system and image
pickup apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is 5 to 49.83 mm at
f/3.5 to 5.05. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.5 | not given | 0.7 | 12.74 | 4.51 | 3.65 |
| 2 | 15.99 | 4.3 | not given | 10.18 | 5.35 | 15.51 | 1.2 |
| 3 | 49.83 | 5.05 | not given | 21.03 | 0.7 | 20.46 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.87 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 14.159 | 0.5 | air |  |
| 3 | 14.802 | 3.34 | 1.863 / 41.97 | element 2 |
| 4 | 402.982 | d4 | air |  |
| 5 | 27.405 | 0.8 | 1.883 / 40.8 | element 3 |
| 6 | 5.248 | 2.43 | air |  |
| 7 | -13.063 | 0.8 | 1.83839 / 43.59 | element 4 |
| 8 | 19.289 | 0.88 | air |  |
| 9 | 15.755 | 1.45 | 1.92286 / 20.88 | element 5 |
| 10 | -72.487 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 7.832 | 1.62 | 1.67302 / 33.67 | element 6 |
| 13 | 45.74 | 0.12 | air |  |
| 14 | 8 | 1.82 | 1.67264 / 56.85 | element 7 |
| 15 | -13.845 | 0.7 | 1.90537 / 24.68 | element 8 |
| 16 | 11.229 | 1.1 | air |  |
| 17 | 25.135 | 1.2 | 1.53048 / 55.72 | element 9, asphere |
| 18 | 472.019 | d18 | air | asphere |
| 19 | -341.116 | 0.7 | 1.62017 / 24.01 | element 10, asphere |
| 20 | 16.082 | 0.3 | air |  |
| 21 | 10.975 | 2.69 | 1.53048 / 55.72 | element 11 |
| 22 | -17.789 | d22 | air | asphere |
| 23 | infinity | 1.36 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 1.83055E-03 | 1.5834E-04 | -5.15039E-06 |
| 18 | 0 | 3.26142E-03 | 2.17858E-04 | 1.68617E-07 |
| 19 | 0 | -3.59496E-04 | 4.97775E-05 | -1.00276E-06 |
| 22 | 0 | -3.68937E-04 | 5.81675E-05 | -1.07259E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.99 | mm | 0.064 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 49.83 | mm | 0.199 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
