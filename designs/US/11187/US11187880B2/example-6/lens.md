# Zoom lens, 17 elements, 13.523 to 31.841 mm, f/2.2

- lens: US11187880B2/example-6
- source: US11187880B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.523 to 31.841
- f_number: 2.2
- half_field_deg: 46.4 to 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 13.523 to 31.841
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
| 1 | 13.523 | 2.2 | 46.399 | 0.788 | 28.546 | 17.745 | 3.282 | 4.229 |
| 2 | 20.742 | 2.2 | 34.396 | 14.699 | 10.865 | 8.268 | 11.336 | 5.389 |
| 3 | 31.841 | 2.2 | 24.035 | 35.498 | 1.313 | 2.231 | 19.931 | 10.582 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.349 | 7.245 | 1.65844 / 50.85 | element 1 |
| 2 | 304.573 | d2 | air |  |
| 3 | 130.126 | 2.889 | 1.834 / 37.16 | element 2 |
| 4 | 25.497 | 10.246 | air |  |
| 5 | 68.724 | 2.626 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 27.12 | 10.723 | air | asphere |
| 7 | -48.807 | 1.983 | 1.497 / 81.61 | element 4 |
| 8 | 65.917 | 5.653 | 2.001 / 29.13 | element 5 |
| 9 | -558.712 | d9 | air |  |
| 10 | 71.205 | 1.72 | 1.59349 / 67 | element 6 |
| 11 | 31.3 | 5.199 | 1.8061 / 33.27 | element 7 |
| 12 | 70.544 | d12 | air |  |
| 13 | 62.104 | 4.709 | 1.58313 / 59.38 | element 8, asphere |
| 14 | -278.076 | 3.837 | air | asphere |
| 15 | infinity | 4.328 | air | stop |
| 16 | -91.521 | 1.969 | 1.91082 / 35.25 | element 9 |
| 17 | 55.705 | 12.84 | 1.59282 / 68.62 | element 10 |
| 18 | -59.969 | 0.263 | air |  |
| 19 | 100.302 | 11.772 | 1.497 / 81.61 | element 11 |
| 20 | -42.615 | 0.263 | air |  |
| 21 | 48.372 | 2.101 | 1.8061 / 33.27 | element 12 |
| 22 | 23.552 | 11.412 | 1.59282 / 68.62 | element 13 |
| 23 | 277.374 | d23 | air |  |
| 24 | 122.542 | 1.26 | 1.762 / 40.1 | element 14 |
| 25 | 17.097 | 3.819 | 1.84666 / 23.78 | element 15 |
| 26 | 24.864 | d26 | air |  |
| 27 | 27.555 | 10.868 | 1.497 / 81.61 | element 16 |
| 28 | -33.889 | 0.803 | air |  |
| 29 | -79.129 | 2.101 | 1.8086 / 40.42 | element 17, asphere |
| 30 | -6330.53 | 19.85 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 6.7221E-06 | -4.9739E-08 | 1.6717E-10 | -3.0099E-13 | 1.9512E-16 |
| 6 | 0 | -1.535E-06 | -7.1845E-08 | 2.3071E-10 | -4.9018E-13 | 3.497E-16 |
| 13 | 0 | -2.1289E-06 | -7.4781E-09 | -9.73E-12 | -1.0329E-14 | 0 |
| 14 | 0 | 5.5325E-06 | -4.2433E-09 | -1.1445E-11 | 0 | 0 |
| 29 | 0 | -8.4066E-06 | -3.7917E-08 | 2.162E-10 | -5.7588E-13 | 0 |
| 30 | 0 | 2.5904E-06 | -3.7773E-08 | 2.4271E-10 | -5.6888E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.523 | mm | 0.0541 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.85 | mm | 0.0794 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 20.742 | mm | 0.083 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.85 | mm | 0.0794 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 31.841 | mm | 0.127 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.85 | mm | 0.0794 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
