# Zoom lens, 18 elements, 18.2 to 195 mm, f/3.39 to 5.92

- lens: US7253965B2/example-6
- source: US7253965B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 195
- f_number: 3.39 to 5.92
- half_field_deg: 39.18 to 4.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction". It has
18 elements and 3 aspheric surfaces. The focal length is 18.2 to 195 mm at f/3.39 to 5.92, with a
half field of 39.18 to 4.07 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.39 | 39.18 | 2.3 | 26.62125 | 9.01461 | 39.00005 |
| 2 | 68.01 | 5.13 | 11.425 | 33.71167 | 9.94876 | 2.72428 | 72.046754 |
| 3 | 195 | 5.92 | 4.065 | 56.78494 | 2 | 1 | 85.151452 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.0864 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 58.5781 | 9.1 | 1.49782 / 82.52 | element 2 |
| 3 | -703.5686 | 0.1 | air |  |
| 4 | 57.7535 | 6.5 | 1.696797 / 55.53 | element 3 |
| 5 | 295.6638 | d5 | air |  |
| 6 | 300.3003 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 123.171 | 1.2 | 1.816 / 46.62 | element 5 |
| 8 | 15.1313 | 7.0493 | air |  |
| 9 | -28.6448 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 50.7903 | 0.2 | air |  |
| 11 | 40.1093 | 5 | 1.84666 / 23.78 | element 7 |
| 12 | -28.3281 | 1.0911 | air |  |
| 13 | -20.5154 | 1 | 1.816 / 46.62 | element 8 |
| 14 | -61.0747 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 30.3522 | 3.5114 | 1.518229 / 58.9 | element 9 |
| 17 | -35.5964 | 0.2 | air |  |
| 18 | 29.5783 | 4.0343 | 1.49782 / 82.52 | element 10 |
| 19 | -24.0429 | 1.2 | 1.85026 / 32.35 | element 11 |
| 20 | 1141.3935 | 1.7299 | air |  |
| 21 | -178.6037 | 1 | 1.816 / 46.62 | element 12 |
| 22 | 1221.177 | 1.1998 | air |  |
| 23 | -40.931 | 2.9628 | 1.800999 / 34.97 | element 13 |
| 24 | -15.1852 | 1 | 1.693501 / 53.2 | element 14 |
| 25 | 1194.9388 | d25 | air |  |
| 26 | 45.8535 | 4 | 1.583129 / 59.46 | element 15, asphere |
| 27 | -56.889 | 0.2 | air | asphere |
| 28 | 1028.4928 | 4.7 | 1.49782 / 82.52 | element 16 |
| 29 | -23.1426 | 0.2023 | air |  |
| 30 | -108.2949 | 1.2 | 1.834807 / 42.71 | element 17 |
| 31 | 21.8681 | 3.1831 | 1.516798 / 64.19 | element 18 |
| 32 | 299.866 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 98 | 1.8339E-05 | -5.6439E-08 | 1.4755E-10 | -8.785E-14 |
| 26 | 7.5914 | -2.7125E-05 | -3.5738E-08 | -1.103E-09 | 0 |
| 27 | -21.6352 | 5.9566E-06 | 2.1454E-08 | -9.0928E-10 | 1.4227E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 68.01 | mm | 0.272 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
