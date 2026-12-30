# Wide-angle lens, 6 elements, 1.87 mm, f/11

- lens: US12135408B2/example-3
- source: US12135408B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.87
- f_number: 11
- half_field_deg: 87.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 1.87 mm at f/11, with a half field of 87.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 87.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80 | 1.1097 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.7539 | 0.7675 | air | asphere |
| 3 | 1.835 | 0.4762 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.3938 | 0.7943 | air | asphere |
| 5 | infinity | 0.0781 | air | stop in the patent, stop |
| 6 | 13.9724 | 1.1808 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.7711 | 0.4156 | air | 6 in the patent, asphere |
| 8 | 2.2687 | 0.6364 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 4.8886 | 0.4677 | air | 8 in the patent, asphere |
| 10 | -5.4372 | 0.6842 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -4.8553 | 0.3386 | air | 10 in the patent, asphere |
| 12 | 1.8325 | 1.45 | 1.53 / 55.8 | 11 in the patent, element 6, asphere |
| 13 | 3.1187 | 0.5905 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.7911 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99.99 | 0.0019266 | -1.2032E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.2304 | -3.8757E-04 | -0.0055188 | -0.0019354 | 0.0033592 | -0.0013545 | 2.7579E-04 | -2.2796E-05 |
| 3 | -1.2226 | 0.021661 | -0.019365 | 0.0029018 | 0 | 0 | 0 | 0 |
| 4 | -0.0924 | 0.081592 | -0.13541 | 0.68303 | -1.7186 | 2.5184 | -2.0078 | 0.69115 |
| 6 | -98.4665 | 0.033871 | -0.38519 | 2.0322 | -5.9396 | 9.8211 | -8.5758 | 3.0717 |
| 7 | 2.2131 | -0.097708 | 0.09707 | -0.093418 | 0.056717 | -0.013693 | -0.0021874 | 0.0013395 |
| 8 | -9.3447 | -0.016312 | 0.0034585 | 5.6847E-05 | -0.0011692 | 9.647E-04 | -2.7375E-04 | 2.5609E-05 |
| 9 | -31.2996 | 0.022347 | -0.056048 | 0.044133 | -0.021924 | 0.0069003 | -0.0011826 | 8.2298E-05 |
| 10 | -56.1254 | 0.055178 | -0.070779 | 0.040918 | -0.01412 | 0.0031226 | -4.2228E-04 | 2.5887E-05 |
| 11 | 2.821 | -0.019066 | 0.013607 | -0.010054 | 0.0065827 | -0.0020971 | 3.116E-04 | -1.7661E-05 |
| 12 | -5.3292 | -0.0095164 | -0.0049435 | 0.0032227 | -8.1158E-04 | 1.0696E-04 | -7.1475E-06 | 1.9116E-07 |
| 13 | -0.094 | -0.046205 | 0.008483 | -0.0013074 | 1.065E-04 | -3.6526E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | 61.14 | mm | 0.489 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.24 | mm | 0.0259 | printed | lens table of Example 3 in text.md |
| f_element6 | focal length of element 6 in air |  | 6.06 | mm | 0.0485 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -15.92 | mm | 0.127 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.49 | mm | 0.0359 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 7.4 | mm | 0.0592 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.85249). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
