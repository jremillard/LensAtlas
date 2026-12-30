# Zoom lens, 15 elements, 4.628 to 36.874 mm, f/1.656 to 2.823

- lens: US7126760B2/example-2
- source: US7126760B2
- example: Example 2, table 4 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.628 to 36.874
- f_number: 1.656 to 2.823
- half_field_deg: 34.712 to 4.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Image stabilizing zoom
lens". It has 15 elements and 6 aspheric surfaces. The focal length is 4.628 to 36.874 mm at f/1.656
to 2.823, with a half field of 34.712 to 4.61 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.628 | 1.656 | 34.712 | 1 | 35 | 12.4 | 2 | 3.388861 |
| 2 | 24.756 | 2.453 | 6.847 | 27.8 | 8.2 | 9.141 | 5.259 | 3.389001 |
| 3 | 36.874 | 2.823 | 4.61 | 31.5 | 4.5 | 9.667 | 5.259 | 2.863772 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -325.774 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 68.993 | 7.85 | 1.49699 / 81.6 | element 2 |
| 3 | -149.075 | 0.2 | air |  |
| 4 | 91.846 | 4.7 | 1.806 / 40.7 | element 3 |
| 5 | -715.534 | 0.2 | air |  |
| 6 | 41.916 | 5.3 | 1.83499 / 42.7 | element 4 |
| 7 | 109.233 | d7 | air |  |
| 8 | 109.233 | 1 | 1.83499 / 42.7 | element 5 |
| 9 | 9.832 | 6 | air |  |
| 10 | -22.69 | 1.35 | 1.60602 / 57.4 | element 6, asphere |
| 11 | 22.69 | 1.35 | air | asphere |
| 12 | 25.818 | 3.6 | 1.84665 / 23.8 | element 7 |
| 13 | -25.818 | 1 | 1.83401 / 37.2 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 24.702 | 3 | 1.5145 / 63.1 | element 9, asphere |
| 17 | -24.702 | 0.8 | air | asphere |
| 18 | infinity | 1.05 | 1.80518 / 25.4 | element 10 |
| 19 | 60 | 3.5 | air |  |
| 20 | -23.127 | 1 | 1.6968 / 55.6 | element 11 |
| 21 | 23.127 | 1.8 | 1.84665 / 23.8 | element 12 |
| 22 | infinity | d22 | air |  |
| 23 | 28.398 | 3 | 1.48749 / 70.4 | element 13 |
| 24 | -28.398 | 1 | 1.84665 / 23.8 | element 14 |
| 25 | 54.75 | 1 | air |  |
| 26 | 14.961 | 4.5 | 1.5145 / 63.1 | element 15, asphere |
| 27 | -14.961 | d27 | air | asphere |
| 28 | infinity | 20 | 1.58913 / 61.2 | plate |
| 29 | infinity | 3 | 1.51633 / 64.1 | plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 1.19362 | 3.38265E-05 | 1.2921E-07 | -5.83703E-10 |
| 11 | 1.19362 | -3.38265E-05 | -1.2921E-07 | 5.83703E-10 |
| 16 | -0.132081 | -1.36623E-05 | -1.84002E-08 | 0 |
| 17 | -0.132081 | 1.36623E-05 | 1.84002E-08 | 0 |
| 26 | -1.40836 | -3.04113E-05 | 8.76971E-08 | 0 |
| 27 | -1.40836 | 3.04113E-05 | -8.76971E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.628 | mm | 0.0185 | printed | Example 2, table 4 in text.md |
| f_2 | focal length | position 2 | 24.756 | mm | 0.099 | printed | Example 2, table 4 in text.md |
| f_3 | focal length | position 3 | 36.874 | mm | 0.147 | printed | Example 2, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
