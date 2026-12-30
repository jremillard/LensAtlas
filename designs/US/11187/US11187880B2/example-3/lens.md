# Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2

- lens: US11187880B2/example-3
- source: US11187880B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.523 to 31.84
- f_number: 2.2
- half_field_deg: 46.4 to 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 13.523 to 31.84
mm at f/2.2, with a half field of 46.4 to 24.04 degrees. The table gives 3 positions.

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
| 1 | 13.523 | 2.2 | 46.399 | 0.788 | 31.287 | 17.249 | 3.282 | 4.164 |
| 2 | 20.742 | 2.2 | 34.395 | 17.07 | 12.755 | 8.612 | 10.779 | 5.403 |
| 3 | 31.84 | 2.2 | 24.036 | 33.35 | 1.313 | 3.459 | 19.666 | 10.892 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.38 | 6.5 | 1.717 / 47.98 | element 1 |
| 2 | 227.77 | d2 | air |  |
| 3 | 117.378 | 3.151 | 1.834 / 37.34 | element 2 |
| 4 | 24.995 | 9.517 | air |  |
| 5 | 58.067 | 2.626 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 26.223 | 11.955 | air | asphere |
| 7 | -50.973 | 1.983 | 1.497 / 81.61 | element 4 |
| 8 | 52.019 | 6.659 | 2.001 / 29.13 | element 5 |
| 9 | 1282.529 | d9 | air |  |
| 10 | 57.845 | 2.232 | 1.59349 / 67 | element 6 |
| 11 | 48.205 | 3.863 | 1.84666 / 23.78 | element 7 |
| 12 | 74.404 | d12 | air |  |
| 13 | 158.33 | 3.643 | 1.58313 / 59.38 | element 8, asphere |
| 14 | -160.994 | 4.01 | air | asphere |
| 15 | infinity | 3.638 | air | stop |
| 16 | -174.892 | 2.101 | 1.72047 / 34.71 | element 9 |
| 17 | 48.612 | 11.265 | 1.59282 / 68.62 | element 10 |
| 18 | -77.512 | 0.263 | air |  |
| 19 | 107.992 | 12.342 | 1.497 / 81.61 | element 11 |
| 20 | -41.323 | 0.263 | air |  |
| 21 | 59.773 | 2.101 | 1.8061 / 33.27 | element 12 |
| 22 | 23.768 | 12.103 | 1.59282 / 68.62 | element 13 |
| 23 | 800.73 | d23 | air |  |
| 24 | 204.641 | 1.26 | 1.762 / 40.1 | element 14 |
| 25 | 17.181 | 3.866 | 1.84666 / 23.78 | element 15 |
| 26 | 26.153 | d26 | air |  |
| 27 | 28.25 | 10.584 | 1.497 / 81.61 | element 16 |
| 28 | -35.218 | 0.688 | air |  |
| 29 | -103.89 | 1.838 | 1.8086 / 40.42 | element 17, asphere |
| 30 | infinity | 19.847 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 7.4972E-06 | -3.0177E-08 | 3.7983E-11 | 4.3914E-15 | -5.7241E-17 |
| 6 | 0 | -5.0236E-07 | -4.4365E-08 | 2.2291E-11 | 5.2462E-14 | -1.5899E-16 |
| 13 | 0 | -5.6908E-06 | -8.9796E-09 | 2.7547E-11 | -8.3343E-15 | 0 |
| 14 | 0 | 2.4077E-06 | -5.0212E-09 | 2.9044E-11 | 0 | 0 |
| 29 | 0 | -1.4146E-05 | 3.3607E-08 | -1.0652E-10 | -2.4324E-14 | 0 |
| 30 | 0 | -3.8458E-06 | 3.848E-08 | -9.6114E-11 | -6.8648E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.523 | mm | 0.0541 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.733 | mm | 0.151 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 20.742 | mm | 0.083 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.733 | mm | 0.151 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 31.84 | mm | 0.127 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.733 | mm | 0.151 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 19.847),
  `bf_2` (calculated 19.8465), `bf_3` (calculated 19.8472). The patent means something else, or the
  number was misread.
