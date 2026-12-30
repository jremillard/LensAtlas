# Zoom lens, 9 elements, 7.009 to 35.002 mm, f/2.84 to 3.88

- lens: US8520135B2/example-1
- source: US8520135B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.009 to 35.002
- f_number: 2.84 to 3.88
- half_field_deg: 30.3 to 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 7 aspheric surfaces. The focal
length is 7.009 to 35.002 mm at f/2.84 to 3.88, with a half field of 30.3 to 15.15 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.00943 | 2.84 | 30.3 | 0.65 | 17.19034 | 0.8 | 7.65597 | 2.12115 |
| 2 | 15.64607 | 2.9504 | 15.15 | 8.83784 | 6.04002 | 0.79787 | 6.424 | 5.35351 |
| 3 | 35.00249 | 3.8784 | 15.15 | 14.65673 | 1.50167 | 0.79787 | 15.77566 | 4.13256 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.445 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 13.8156 | 2.7 | 1.73077 / 40.51 | element 2 |
| 3 | -192.7244 | d3 | air | asphere |
| 4 | 43.7694 | 0.7 | 1.6968 / 55.53 | element 3 |
| 5 | 10.8906 | 2.2 | air |  |
| 6 | -15.3637 | 1 | 1.63494 / 23.22 | element 4, asphere |
| 7 | -6.7944 | 0.9 | 1.7432 / 49.34 | element 5, asphere |
| 8 | -208.001 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 24.1688 | 1.8 | 1.7425 / 49.2 | element 6, asphere |
| 11 | -19.2188 | 0.15 | air | asphere |
| 12 | 5.4497 | 2.7 | 1.6968 / 55.53 | element 7 |
| 13 | 13.4248 | 0.6 | 1.84666 / 23.78 | element 8 |
| 14 | 4.2048 | d14 | air |  |
| 15 | 10.9456 | 2 | 1.58313 / 59.46 | element 9, asphere |
| 16 | -35.4704 | d16 | air |  |
| 17 | infinity | 0.758 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.4787 | air |  |
| 19 | infinity | 0.3989 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.3603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -0.1059 | 3.46E-07 | 4.6678E-09 |
| 6 | -0.6957 | -1.2458E-04 | 3.0542E-06 |
| 7 | -0.7528 | -4.3041E-04 | 2.1935E-05 |
| 8 | -0.969 | -1.3472E-04 | 7.2254E-06 |
| 10 | 3.7659 | -3.8282E-04 | 1.5704E-05 |
| 11 | -0.9658 | -2.2045E-04 | 1.4126E-05 |
| 15 | -0.9236 | 3.1124E-05 | 2.9451E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.00943 | mm | 0.028 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.36028 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 30.3 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.64607 | mm | 0.0626 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.35268 | mm | 0.00782 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 35.00249 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.35989 | mm | 0.0175 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
