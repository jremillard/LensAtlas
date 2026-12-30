# Zoom lens, 16 elements, 5.919 to 33.448 mm, f/2.89 to 3.34

- lens: US6718132B2/example-3
- source: US6718132B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.919 to 33.448
- f_number: 2.89 to 3.34
- half_field_deg: 30.6 to 5.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus and portable
information terminal apparatus". It has 16 elements and 5 aspheric surfaces. The focal length is
5.919 to 33.448 mm at f/2.89 to 3.34, with a half field of 30.6 to 5.97 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.919 | 2.893 | 30.597 | 1.383 | 13.898 | 6.684 | 2.501 | 2.327 |
| 2 | 13.989 | not given | not given | 7.918 | 7.363 | 2.189 | 7.08 | 2.244 |
| 3 | 33.448 | 3.342 | 5.974 | 14.291 | 0.99 | 1.01 | 8.758 | 1.745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.775 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 17.574 | 3.074 | 1.48749 / 70.4 | element 2 |
| 3 | 185.582 | 0.1 | air |  |
| 4 | 25.927 | 2.08 | 1.72916 / 54.7 | element 3 |
| 5 | 229.083 | d5 | air |  |
| 6 | -31.934 | 0.04 | 1.5194 / 52.1 | element 4, asphere |
| 7 | -45.433 | 0.8 | 1.8061 / 33.3 | element 5 |
| 8 | 7.198 | 2.003 | air |  |
| 9 | -12.589 | 0.8 | 1.48749 / 70.4 | element 6 |
| 10 | 10.383 | 1.818 | 1.84666 / 23.8 | element 7 |
| 11 | -129.968 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 12.124 | 0.04 | 1.5194 / 52.1 | element 8, asphere |
| 14 | 12.016 | 1.264 | 1.48749 / 70.4 | element 9 |
| 15 | 33.618 | d15 | air |  |
| 16 | 8.25 | 0.04 | 1.5194 / 52.1 | element 10, asphere |
| 17 | 8.301 | 2.73 | 1.48749 / 70.4 | element 11 |
| 18 | -51.352 | 0.388 | air |  |
| 19 | 22.209 | 1.771 | 1.58313 / 59.5 | element 12, asphere |
| 20 | -18.512 | 0.1 | air |  |
| 21 | 121.29 | 2.306 | 1.7725 / 49.6 | element 13 |
| 22 | -12.334 | 0.8 | 1.71736 / 29.5 | element 14 |
| 23 | 5.53 | d23 | air |  |
| 24 | 9.624 | 0.04 | 1.5194 / 52.1 | element 15, asphere |
| 25 | 9.255 | 2.595 | 1.51823 / 59 | element 16 |
| 26 | -68.652 | d26 | air |  |
| 27 | infinity | 0.927 | 1.54892 / 69.3 |  |
| 28 | infinity | 0.8 | air |  |
| 29 | infinity | 0.5 | 1.5 / 64 |  |
| 30 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.06128E-04 | -9.12096E-07 | -4.30561E-08 | 1.09813E-09 |
| 13 | -3.9895 | 1.89732E-04 | -6.50497E-06 | 5.10027E-07 | -1.95031E-08 |
| 16 | -0.64394 | 8.51623E-05 | 1.80838E-06 | -2.98161E-08 | 2.28622E-09 |
| 19 | -28.4866 | -1.01774E-04 | -1.04454E-05 | 1.60236E-07 | -3.04227E-09 |
| 24 | -0.03639 | 7.11396E-05 | 7.22409E-06 | -4.57801E-07 | 1.20054E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.919 | mm | 0.0237 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.989 | mm | 0.056 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 33.448 | mm | 0.134 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
