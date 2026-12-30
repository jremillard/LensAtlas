# Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2

- lens: US11187880B2/example-5
- source: US11187880B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.523 to 31.84
- f_number: 2.2
- half_field_deg: 46.4 to 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 13.523 to 31.84
mm at f/2.2, with a half field of 46.4 to 23.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.523 | 2.2 | 46.399 | 0.788 | 24.836 | 21.211 | 3.321 | 4.001 |
| 2 | 20.742 | 2.2 | 46.399 | 16.549 | 10.385 | 9.696 | 11.112 | 4.831 |
| 3 | 31.84 | 2.2 | 23.1995 | 31.932 | 1.313 | 2.843 | 20.463 | 9.549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.661 | 7.474 | 1.65844 / 50.85 | element 1 |
| 2 | 216.264 | d2 | air |  |
| 3 | 103.052 | 3.02 | 1.91082 / 35.25 | element 2 |
| 4 | 23.682 | 10.138 | air |  |
| 5 | 81.876 | 2.626 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 29.732 | 10.395 | air | asphere |
| 7 | -45.52 | 1.983 | 1.497 / 81.61 | element 4 |
| 8 | 60.836 | 6.396 | 2.001 / 29.13 | element 5 |
| 9 | -533.026 | d9 | air |  |
| 10 | 76.916 | 1.851 | 1.48749 / 70.44 | element 6 |
| 11 | 52.134 | 3.92 | 1.84666 / 23.78 | element 7 |
| 12 | 99.241 | d12 | air |  |
| 13 | 142.657 | 3.6 | 1.58313 / 59.38 | element 8, asphere |
| 14 | -199.337 | 3.939 | air | asphere |
| 15 | infinity | 3.29 | air | stop |
| 16 | -270.726 | 2.101 | 1.762 / 40.1 | element 9 |
| 17 | 38.165 | 13.73 | 1.59282 / 68.62 | element 10 |
| 18 | -61.732 | 0.263 | air |  |
| 19 | 80.155 | 13.545 | 1.497 / 81.61 | element 11 |
| 20 | -42.906 | 0.263 | air |  |
| 21 | 64.916 | 2.101 | 1.8061 / 33.27 | element 12 |
| 22 | 22.495 | 11.998 | 1.59282 / 68.62 | element 13 |
| 23 | 224.702 | d23 | air |  |
| 24 | 227.061 | 1.26 | 1.762 / 40.1 | element 14 |
| 25 | 17.38 | 3.792 | 1.84666 / 23.78 | element 15 |
| 26 | 26.633 | d26 | air |  |
| 27 | 27.802 | 10.871 | 1.497 / 81.61 | element 16 |
| 28 | -34.411 | 0.669 | air |  |
| 29 | -103.935 | 1.838 | 1.8086 / 40.42 | element 17, asphere |
| 30 | infinity | 19.851 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 1.1671E-05 | -6.0195E-08 | 1.7505E-10 | -3.0259E-13 | 1.849E-16 |
| 6 | 0 | 4.1973E-06 | -8.1751E-08 | 2.3628E-10 | -5.1144E-13 | 3.9485E-16 |
| 13 | 0 | -5.029E-06 | -7.327E-09 | 1.6227E-11 | -8.3007E-15 | 0 |
| 14 | 0 | 2.905E-06 | -3.6769E-09 | 1.6458E-11 | 0 | 0 |
| 29 | 0 | -1.493E-05 | 1.6288E-08 | 2.2616E-11 | -2.982E-13 | 0 |
| 30 | 0 | -4.2085E-06 | 2.2644E-08 | 3.2079E-11 | -2.5433E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.523 | mm | 0.0541 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.74 | mm | 0.151 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 20.742 | mm | 0.083 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.74 | mm | 0.151 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 31.84 | mm | 0.127 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.74 | mm | 0.151 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 19.8495),
  `bf_2` (calculated 19.8506), `bf_3` (calculated 19.8499). The patent means something else, or the
  number was misread.
