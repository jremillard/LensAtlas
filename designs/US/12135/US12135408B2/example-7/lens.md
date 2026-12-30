# Wide-angle lens, 6 elements, 1.87 mm, f/11

- lens: US12135408B2/example-7
- source: US12135408B2
- example: Example 7, in text.md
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
| 1 | 44.4393 | 0.984 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.6961 | 1.1084 | air | asphere |
| 3 | 1.994 | 0.4688 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.5108 | 0.6293 | air | asphere |
| 5 | infinity | 0.0626 | air | stop in the patent, stop |
| 6 | -273.6515 | 1.1054 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.3412 | 0.4505 | air | 6 in the patent, asphere |
| 8 | 2.3227 | 0.7891 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 3.1163 | 0.3297 | air | 8 in the patent, asphere |
| 10 | 58.5452 | 0.9042 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -4.8976 | 0.2549 | air | 10 in the patent, asphere |
| 12 | 2.0235 | 1.2909 | 1.53 / 55.8 | 11 in the patent, element 6, asphere |
| 13 | 2.6922 | 0.5905 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.8125 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 60.7497 | 0.0012169 | -7.5778E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.0993 | 0.013264 | -0.0031907 | -0.0017399 | 5.1376E-04 | 8.1654E-05 | -3.9222E-05 | 3.4064E-06 |
| 3 | -1.5357 | 0.031206 | -0.034094 | 0.0068593 | 0 | 0 | 0 | 0 |
| 4 | -0.0461 | 0.089257 | -0.23116 | 1.1425 | -3.2946 | 5.6192 | -5.0693 | 1.9179 |
| 6 | -99.99 | 0.034758 | -0.68627 | 4.4545 | -16.236 | 33.443 | -36.372 | 16.228 |
| 7 | 1.8949 | -0.097433 | 0.10392 | -0.11837 | 0.091187 | -0.038504 | 0.0057679 | 6.2938E-04 |
| 8 | -10.7332 | -0.019591 | 0.0084483 | -0.005007 | 0.0024026 | -5.2098E-04 | 3.6338E-05 | 7.9273E-07 |
| 9 | -12.7129 | -2.4605E-04 | -0.023907 | 0.020174 | -0.010669 | 0.0033449 | -5.4244E-04 | 3.4955E-05 |
| 10 | -99.99 | 0.043327 | -0.049661 | 0.032583 | -0.013834 | 0.0035526 | -5.0514E-04 | 3.0185E-05 |
| 11 | 2.4954 | -0.03314 | 0.027989 | -0.013275 | 0.0051938 | -0.0012587 | 1.5673E-04 | -7.6864E-06 |
| 12 | -5.4782 | -0.025125 | 0.0048594 | -8.2862E-04 | 1.4158E-04 | -1.3388E-05 | 5.5893E-07 | -6.6044E-09 |
| 13 | -0.3373 | -0.060891 | 0.011325 | -0.0016984 | 1.4581E-04 | -5.3341E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | lens table of Example 7 in text.md |
| f_element5 | focal length of element 5 in air |  | 8.61 | mm | 0.0689 | printed | lens table of Example 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.37 | mm | 0.027 | printed | lens table of Example 7 in text.md |
| f_element6 | focal length of element 6 in air |  | 9.26 | mm | 0.0741 | printed | lens table of Example 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -15.98 | mm | 0.128 | printed | lens table of Example 7 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.47 | mm | 0.0358 | printed | lens table of Example 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 12.86 | mm | 0.103 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.8516). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
