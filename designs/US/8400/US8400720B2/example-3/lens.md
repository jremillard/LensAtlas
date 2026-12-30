# Projection zoom lens, 15 elements, 34.01 to 61.37 mm, f/2.02 to 2.89

- lens: US8400720B2/example-3
- source: US8400720B2
- example: Example 3, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.01 to 61.37
- f_number: 2.02 to 2.89
- half_field_deg: 21 to 12.1
- wavelength_um: 0.55
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and image projection apparatus including
the same". It has 15 elements with 2 aspheric surfaces. The focal length is 34.01 to 61.37 mm at
f/2.02 to 2.89, with a half field of 21 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d14 | d17 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 34.01 | 2.02 | 21 | 37.85 | 22.24 | 5.06 | 1.5 | 1 | 7.096242 |
| 2 | 47.98 | 2.47 | 15.25 | 13.91 | 17.8 | 8.19 | 5.08 | 22.68 | 6.745078 |
| 3 | 61.37 | 2.89 | 12.1 | 3.7 | 3.72 | 7.61 | 15.87 | 36.75 | 6.320611 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.17 | 7 | 1.8118 / 25.42 |  |
| 2 | 21.78 | 8.64 | air |  |
| 3 | 110.05 | 2.5 | 1.5852 / 59.38 | asphere |
| 4 | 36.17 | 8.88 | air | asphere |
| 5 | -35.74 | 1.8 | 1.489 / 70.24 |  |
| 6 | 2311.56 | 3.39 | 1.8118 / 25.42 |  |
| 7 | -84.96 | 3.02 | air |  |
| 8 | -192.83 | 2.86 | 1.732 / 54.68 |  |
| 9 | -74.43 | d9 | air |  |
| 10 | 53.94 | 4.45 | 1.4983 / 81.54 |  |
| 11 | 675.65 | d11 | air |  |
| 12 | 52.32 | 3.66 | 1.8118 / 25.42 |  |
| 13 | 339.26 | 5 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -2377.11 | 1.5 | 1.7038 / 30.13 |  |
| 16 | 25.85 | 5.66 | 1.5181 / 64.14 |  |
| 17 | -242.66308 | d17 | air |  |
| 18 | 39.61 | 7.47 | 1.5181 / 64.14 |  |
| 19 | -73.31 | 1 | 1.6771 / 32.10 |  |
| 20 | 30.82 | 6.65 | air |  |
| 21 | -21.62 | 1.35 | 1.7249 / 34.71 |  |
| 22 | 86.31 | 8.35 | 1.489 / 70.24 |  |
| 23 | -27.32 | 0.5 | air |  |
| 24 | 125.75 | 7.61 | 1.4983 / 81.54 |  |
| 25 | -40.94 | d25 | air |  |
| 26 | 81.05 | 4.56 | 1.8155 / 22.76 |  |
| 27 | -408.82 | 1.5 | air |  |
| 28 | infinity | 31.74 | 1.5163 / 64.14 | plane plate |
| 29 | infinity | 7.5 | 1.5163 / 64.14 | plane plate |
| 30 | infinity | 19.5 | 1.8052 / 25.43 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.549E-06 | 6.345E-09 | -6.794E-12 | -3.129E-14 | -5.614E-18 |
| 4 | 0 | -1.11E-05 | -1.642E-09 | 6.919E-12 | -1.195E-13 | 9.148E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.01 | mm | 0.136 | printed | Table 3 |
| f_2 | focal length | position 2 | 47.98 | mm | 0.192 | printed | Table 3 |
| f_3 | focal length | position 3 | 61.37 | mm | 0.245 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image distance is used behind the last prism; the patent prints only the back focus
  in air.
- The table prints the indices for about 550 nm, the green reference wavelength of the patent,
  although the heading says nd: S-FSL5 1.4890, S-BSL7 1.5181. The Abbe numbers are those of the d
  line. Surface 28 is missing in the table. The first prism of example 4, 31.74 long, is used; the
  image then lies as in the other examples. The two prisms have indices for the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
