# Zoom lens, 16 elements, 11.201 to 22.496 mm, f/3.58 to 4.61

- lens: US9019620B2/example-5
- source: US9019620B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.201 to 22.496
- f_number: 3.58 to 4.61
- half_field_deg: 51.73 to 32.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image sensing optical device and
digital appliance". It has 16 elements and 4 aspheric surfaces. The focal length is 11.201 to 22.496
mm at f/3.58 to 4.61, with a half field of 51.73 to 32.26 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 11.201 | 3.58 | 51.733 | 29.163 | 1.5 | 6.089 | 14.772805 |
| 2 | 16.849 | 4.095 | 40.124 | 12.072 | 2.842 | 4.747 | 18.376131 |
| 3 | 22.496 | 4.61 | 32.261 | 3.783 | 3.919 | 3.67 | 22.112129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.496 | 2.3 | 1.7725 / 49.62 | element 1 |
| 2 | 18.142 | 5.772 | air |  |
| 3 | 37.036 | 1.7 | 1.8086 / 40.42 | element 2, asphere |
| 4 | 16.409 | 10.053 | air | asphere |
| 5 | 23.813 | 8.628 | 1.68893 / 31.16 | element 3 |
| 6 | -50.005 | 1.006 | air |  |
| 7 | -43.191 | 1.3 | 1.83481 / 42.72 | element 4 |
| 8 | 46.096 | d8 | air |  |
| 9 | infinity | 2.236 | air | stop |
| 10 | 20.264 | 4.313 | 1.74077 / 27.76 | element 5 |
| 11 | -9.259 | 0.01 | 1.514 / 42.84 | element 6 |
| 12 | -9.259 | 0.6 | 1.8061 / 33.27 | element 7 |
| 13 | 32.787 | 0.743 | air |  |
| 14 | 16.106 | 3.711 | 1.497 / 81.61 | element 8 |
| 15 | -14.427 | 0.998 | air |  |
| 16 | -13.046 | 0.6 | 1.7552 / 27.53 | element 9 |
| 17 | 29.111 | 0.01 | 1.514 / 42.84 | element 10 |
| 18 | 29.111 | 2.226 | 1.497 / 81.61 | element 11 |
| 19 | -67.197 | 0.233 | air |  |
| 20 | 19.629 | 4.021 | 1.58313 / 59.38 | element 12, asphere |
| 21 | -14.029 | d21 | air | asphere |
| 22 | 35.149 | 0.7 | 1.8042 / 46.5 | element 13 |
| 23 | 11.966 | d23 | air |  |
| 24 | 93.067 | 4.938 | 1.76182 / 26.61 | element 14 |
| 25 | -10.101 | 0.01 | 1.514 / 42.84 | element 15 |
| 26 | -10.101 | 0.9 | 1.91082 / 35.25 | element 16 |
| 27 | 88.389 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 9.254E-05 | -3.2062E-07 | -2.3017E-10 | 4.3215E-12 | -7.6867E-15 |
| 4 | 0 | 7.9203E-05 | -6.0332E-08 | -5.6795E-09 | 3.2575E-11 | -6.5361E-14 |
| 20 | 0 | -1.2127E-04 | -1.8754E-07 | 5.2217E-10 | -1.8724E-10 | 0 |
| 21 | 0 | 7.6251E-05 | -4.9484E-07 | 2.3225E-09 | -1.6792E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.201 | mm | 0.0448 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.771 | mm | 0.0591 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 16.849 | mm | 0.0674 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 22.496 | mm | 0.09 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
