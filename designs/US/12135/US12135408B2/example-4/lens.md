# Wide-angle lens, 6 elements, 1.87 mm, f/11

- lens: US12135408B2/example-4
- source: US12135408B2
- example: Example 4, in text.md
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
| 1 | 51.3123 | 0.8827 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.7386 | 1.2142 | air | asphere |
| 3 | 1.9317 | 0.4799 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.5302 | 0.5877 | air | asphere |
| 5 | infinity | 0.0563 | air | stop in the patent, stop |
| 6 | -105.6164 | 1.1231 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.6504 | 0.479 | air | 6 in the patent, asphere |
| 8 | 2.3526 | 0.7699 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 5.9971 | 0.4645 | air | 8 in the patent, asphere |
| 10 | -4.3889 | 0.7634 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -4.9108 | 0.0842 | air | 10 in the patent, asphere |
| 12 | 1.6651 | 1.45 | 1.53 / 55.8 | 11 in the patent, element 6, asphere |
| 13 | 2.7652 | 0.5906 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.8344 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 80.9185 | 0.0012949 | -8.357E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.0871 | 0.0068868 | -0.0036145 | -2.9314E-04 | 1.4622E-04 | 6.1427E-05 | -2.1257E-05 | 1.6719E-06 |
| 3 | -1.7174 | 0.016856 | -0.029755 | 0.0070073 | 0 | 0 | 0 | 0 |
| 4 | -0.3195 | 0.064502 | -0.17936 | 0.86103 | -2.382 | 3.9007 | -3.3904 | 1.245 |
| 6 | -99.99 | 0.036364 | -0.73168 | 4.8747 | -18.215 | 38.446 | -42.853 | 19.603 |
| 7 | 2.4279 | -0.088074 | 0.072869 | -0.076347 | 0.049216 | -0.01439 | -9.1794E-04 | 0.0010099 |
| 8 | -9.4336 | -0.0055379 | -0.0017057 | 2.9045E-04 | -5.9467E-04 | 5.0862E-04 | -1.2872E-04 | 1.0435E-05 |
| 9 | -39.1353 | 0.012814 | -0.035902 | 0.024478 | -0.011705 | 0.0035186 | -5.5063E-04 | 3.411E-05 |
| 10 | -63.0516 | 0.056579 | -0.061381 | 0.034077 | -0.012954 | 0.0032879 | -4.8588E-04 | 3.0345E-05 |
| 11 | 2.776 | -0.018081 | 0.015869 | -0.0092783 | 0.0041333 | -9.9505E-04 | 1.1455E-04 | -4.9661E-06 |
| 12 | -5.4714 | -0.0075024 | -0.0033703 | 0.0017705 | -4.3553E-04 | 6.0995E-05 | -4.3697E-06 | 1.239E-07 |
| 13 | -0.2997 | -0.049202 | 0.0089282 | -0.0015092 | 1.3816E-04 | -5.1576E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | lens table of Example 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -158.21 | mm | 1.27 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.43 | mm | 0.0274 | printed | lens table of Example 4 in text.md |
| f_element6 | focal length of element 6 in air |  | 5.45 | mm | 0.0436 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -21.88 | mm | 0.175 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 5.13 | mm | 0.041 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 6.84 | mm | 0.0547 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.85158). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
