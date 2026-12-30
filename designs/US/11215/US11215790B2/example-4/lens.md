# Zoom lens, 12 elements, 1 to 3.357 mm, f/1.89 to 2.89

- lens: US11215790B2/example-4
- source: US11215790B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.357
- f_number: 1.89 to 2.89
- half_field_deg: 42.67 to 14.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 12 elements and 6 aspheric surfaces. The focal length is 1 to
3.357 mm at f/1.89 to 2.89, with a half field of 42.67 to 14.52 degrees. The table gives 3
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
| 1 | 1 | 1.88928 | 42.6703 | 0.0636 | 1.9834 | 0.0663 | 0.8113 | 0.4321 |
| 2 | 1.92696 | 2.82255 | 25.2683 | 0.677 | 0.7169 | 0.6972 | 0.6662 | 0.4216 |
| 3 | 3.35673 | 2.88619 | 14.5178 | 1.3697 | 0.1626 | 0.9499 | 0.9281 | 0.4152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2141 | 0.0884 | 1.94595 / 17.98 | element 1 |
| 2 | 2.3453 | 0.4309 | 1.816 / 46.59 | element 2 |
| 3 | 17.3395 | d3 | air |  |
| 4 | 16.3087 | 0.0884 | 1.7433 / 49.32 | element 3 |
| 5 | 0.9531 | 0.6022 | air | asphere |
| 6 | -1.8874 | 0.0552 | 1.6968 / 55.52 | element 4 |
| 7 | 57.6296 | 0.0282 | air |  |
| 8 | 3.4874 | 0.1699 | 2.00272 / 19.32 | element 5 |
| 9 | 111.2282 | d9 | air |  |
| 10 | infinity | 0.221 | air | stop |
| 11 | 1.3816 | 0.3432 | 1.72903 / 54.04 | element 6, asphere |
| 12 | -7.376 | 0.0247 | air | asphere |
| 13 | 1.4205 | 0.2445 | 1.497 / 81.73 | element 7 |
| 14 | 5.5815 | 0.0442 | 1.68893 / 31.16 | element 8 |
| 15 | 0.9507 | 0.4486 | air |  |
| 16 | 2.2113 | 0.0442 | 1.85026 / 32.35 | element 9 |
| 17 | 1.1215 | 0.3315 | 1.62299 / 58.12 | element 10 |
| 18 | -3.5608 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 5.0681 | 0.0552 | 1.73077 / 40.51 | element 11, asphere |
| 21 | 2.0224 | d21 | air | asphere |
| 22 | 1.7141 | 0.2669 | 1.77377 / 47.18 | element 12, asphere |
| 23 | 3.557 | d23 | air |  |
| 24 | infinity | 0.0519 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.0898 | air |  |
| 26 | infinity | 0.0773 | 1.5168 / 63.88 |  |
| 27 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.5859E-02 | -5.6063E-02 | 7.7839E-02 | -1.3757E-01 |
| 11 | 0 | -4.0586E-02 | 2.6733E-03 | -1.7504E-03 | 0 |
| 12 | 0 | 2.9516E-02 | 6.5358E-03 | 0 | 0 |
| 20 | 0 | 8.3482E-02 | -7.8078E-02 | 0 | 0 |
| 21 | 0 | 9.8739E-02 | -5.5317E-02 | -5.8759E-02 | 0 |
| 22 | 0 | -6.462E-03 | 1.4245E-02 | -2.3396E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.7481 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.6703 deg, position 1 | 0.767 | mm | 0.0153 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.92696 | mm | 0.00771 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.7376 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 3.35673 | mm | 0.0134 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.7312 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
