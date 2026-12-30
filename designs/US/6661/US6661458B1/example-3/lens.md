# Zoom lens, 16 elements, 18.5 to 174.99 mm, f/2.82 to 5.64

- lens: US6661458B1/example-3
- source: US6661458B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 174.99
- f_number: 2.82 to 5.64
- half_field_deg: 32.31 to 3.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus and image pickup
apparatus system". It has 16 elements and 3 aspheric surfaces. The focal length is 18.5 to 174.99 mm
at f/2.82 to 5.64, with a half field of 32.31 to 3.56 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 2.82 | 32.315 | 1.4612 | 42.4839 | 7.3029 | 20.271209 |
| 2 | 58.5 | 4.39 | 10.605 | 13.6059 | 12.8483 | 2.4399 | 53.6133 |
| 3 | 174.99 | 5.64 | 3.565 | 36.1316 | 0.6 | 0.15 | 73.252895 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.5174 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | 63.0842 | 0.5 | air |  |
| 3 | 64.527 | 8.1915 | 1.497 / 81.54 | element 2 |
| 4 | -332.3172 | 0.2 | air |  |
| 5 | 47.6076 | 5.4456 | 1.48749 / 70.23 | element 3 |
| 6 | 199.1227 | d6 | air |  |
| 7 | 256.137 | 1 | 1.7432 / 49.34 | element 4, asphere |
| 8 | 18.9562 | 7.4421 | air |  |
| 9 | -38.4224 | 1 | 1.6968 / 55.53 | element 5 |
| 10 | 57.1666 | 0.15 | air |  |
| 11 | 42.7956 | 5.011 | 1.84666 / 23.78 | element 6 |
| 12 | -47.3345 | 1.3662 | air |  |
| 13 | -27.8501 | 1.2 | 1.6968 / 55.53 | element 7 |
| 14 | -227.3164 | d14 | air |  |
| 15 | infinity | 0.15 | air | stop |
| 16 | 20.0903 | 4.6869 | 1.497 / 81.54 | element 8 |
| 17 | -244.871 | 8.2941 | air |  |
| 18 | 30.0536 | 2.8213 | 1.48749 / 70.23 | element 9, asphere |
| 19 | -276.454 | 0.8582 | air |  |
| 20 | -43.3485 | 1.2 | 1.717 / 47.92 | element 10 |
| 21 | -191.5603 | 2.4059 | air |  |
| 22 | -32.0379 | 1.2 | 1.72825 / 28.46 | element 11 |
| 23 | 53.5963 | d23 | air |  |
| 24 | 26.4185 | 6.5 | 1.72 / 43.69 | element 12 |
| 25 | -73.134 | 2.0972 | air |  |
| 26 | 73.2866 | 4.2122 | 1.497 / 81.54 | element 13 |
| 27 | -28.2129 | 0.7581 | air |  |
| 28 | -23.8555 | 1.2 | 1.68893 / 31.07 | element 14 |
| 29 | 101.489 | 7.3624 | air | asphere |
| 30 | 71.8406 | 3.1036 | 1.84666 / 23.78 | element 15 |
| 31 | -71.9073 | 1.2 | 1.7859 / 44.2 | element 16 |
| 32 | 208.9053 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | 3.76611E-06 | 3.25326E-11 | -1.70986E-11 | 4.20805E-14 |
| 18 | -1.78345 | -4.01049E-06 | -5.5449E-08 | -3.14396E-11 | -2.72846E-12 |
| 29 | 10.1546 | 2.77112E-05 | 9.60025E-09 | 1.57584E-10 | -1.10775E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.27 | mm | 0.0811 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.61 | mm | 0.214 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 174.99 | mm | 0.7 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.25 | mm | 0.293 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
