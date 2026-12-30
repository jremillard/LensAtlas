# Zoom lens, 12 elements, 1 to 3.357 mm, f/1.88 to 2.87

- lens: US11215790B2/example-5
- source: US11215790B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.357
- f_number: 1.88 to 2.87
- half_field_deg: 42.43 to 14.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 12 elements and 6 aspheric surfaces. The focal length is 1 to
3.357 mm at f/1.88 to 2.87, with a half field of 42.43 to 14.53 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.87916 | 42.4317 | 0.0554 | 1.981 | 0.0556 | 0.7739 | 0.469 |
| 2 | 1.92695 | 2.80398 | 25.1887 | 0.6688 | 0.7145 | 0.6865 | 0.6288 | 0.4585 |
| 3 | 3.35671 | 2.86889 | 14.534 | 1.3615 | 0.1602 | 0.9392 | 0.8907 | 0.4521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2044 | 0.0884 | 1.94595 / 17.98 | element 1 |
| 2 | 2.3264 | 0.4309 | 1.816 / 46.59 | element 2 |
| 3 | 17.16 | d3 | air |  |
| 4 | 17.9136 | 0.0884 | 1.7433 / 49.32 | element 3 |
| 5 | 0.9625 | 0.6022 | air | asphere |
| 6 | -2.2918 | 0.0552 | 1.6968 / 55.52 | element 4 |
| 7 | 7.6677 | 0.0282 | air |  |
| 8 | 2.6818 | 0.1699 | 2.00272 / 19.32 | element 5 |
| 9 | 12.6188 | d9 | air |  |
| 10 | infinity | 0.221 | air | stop |
| 11 | 1.3036 | 0.3432 | 1.72903 / 54.04 | element 6, asphere |
| 12 | -11.261 | 0.0247 | air | asphere |
| 13 | 1.3167 | 0.2445 | 1.497 / 81.73 | element 7 |
| 14 | 4.6476 | 0.0442 | 1.68893 / 31.16 | element 8 |
| 15 | 0.8709 | 0.4486 | air |  |
| 16 | 2.6037 | 0.3315 | 1.62299 / 58.12 | element 9 |
| 17 | -1.1215 | 0.0442 | 1.85026 / 32.35 | element 10 |
| 18 | -2.4302 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 4.4199 | 0.0552 | 1.73077 / 40.51 | element 11, asphere |
| 21 | 1.9088 | d21 | air | asphere |
| 22 | 1.9819 | 0.2669 | 1.77377 / 47.18 | element 12, asphere |
| 23 | 5.137 | d23 | air |  |
| 24 | infinity | 0.0519 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.0898 | air |  |
| 26 | infinity | 0.0773 | 1.5168 / 63.88 |  |
| 27 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.7791E-02 | -4.6675E-02 | 7.2601E-02 | -1.1891E-01 |
| 11 | 0 | -3.9866E-02 | -2.1355E-03 | -4.2878E-03 | 0 |
| 12 | 0 | 2.7811E-02 | 4.4447E-03 | 0 | 0 |
| 20 | 0 | 1.1539E-01 | 2.3824E-02 | 0 | 0 |
| 21 | 0 | 1.3406E-01 | 4.492E-02 | -7.4216E-03 | 0 |
| 22 | 0 | -5.6707E-04 | 8.0669E-03 | 2.0901E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.785 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.4317 deg, position 1 | 0.767 | mm | 0.0153 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 1.92695 | mm | 0.00771 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.7745 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 3.35671 | mm | 0.0134 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.7681 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
