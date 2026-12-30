# Wide-angle lens, 6 elements, 1.87 mm, f/11

- lens: US12135408B2/example-2
- source: US12135408B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.87
- f_number: 11
- half_field_deg: 87.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 1.87 mm at f/11, with a half field of 87.2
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
- Half field: 87.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.8417 | 0.9648 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.5585 | 0.8238 | air | asphere |
| 3 | 2.6163 | 0.42 | 1.62 / 23.5 | element 2, asphere |
| 4 | 2.0313 | 0.8264 | air | asphere |
| 5 | infinity | 0.085 | air | stop in the patent, stop |
| 6 | 18.8067 | 1.056 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.7705 | 0.4065 | air | 6 in the patent, asphere |
| 8 | 3.0233 | 0.7801 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 6.5733 | 0.4127 | air | 8 in the patent, asphere |
| 10 | -9.9173 | 0.7102 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -4.8276 | 0.4009 | air | 10 in the patent, asphere |
| 12 | 1.928 | 1.45 | 1.53 / 55.8 | 11 in the patent, element 6, asphere |
| 13 | 2.9809 | 0.5905 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.8531 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 99.99 | 1.5669E-03 | -7.1605E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.96 | 1.5461E-02 | -6.7337E-03 | 3.7756E-04 | -2.1638E-04 | 1.4003E-04 | 3.7021E-05 | -1.2399E-05 |
| 3 | -0.7393 | 3.4946E-02 | -2.3179E-02 | 2.6936E-03 | 0 | 0 | 0 | 0 |
| 4 | -0.0833 | 9.737E-02 | -6.6705E-02 | 2.6421E-01 | -5.6865E-01 | 7.5517E-01 | -5.3454E-01 | 1.6076E-01 |
| 6 | 26.1965 | 3.6796E-02 | -3.6799E-01 | 1.869E+00 | -5.2531E+00 | 8.3818E+00 | -7.0904E+00 | 2.4715E+00 |
| 7 | 0 | -5.9527E-02 | 5.277E-02 | -4.4458E-02 | 1.8599E-02 | 5.5036E-03 | -8.465E-03 | 2.3913E-03 |
| 8 | -7.4333 | -3.3142E-02 | 2.6736E-02 | -1.3044E-02 | 3.9835E-03 | -5.2018E-04 | -2.6957E-05 | 9.3045E-06 |
| 9 | -22.7501 | 1.0462E-02 | -4.1849E-02 | 3.8705E-02 | -1.9498E-02 | 5.677E-03 | -8.8558E-04 | 5.6921E-05 |
| 10 | -99.99 | 4.8843E-02 | -6.1866E-02 | 3.4395E-02 | -9.1933E-03 | 8.4436E-04 | 7.0166E-05 | -1.2828E-05 |
| 11 | 0 | -2.9056E-02 | 2.4966E-02 | -1.816E-02 | 1.0483E-02 | -3.2538E-03 | 4.9375E-04 | -2.8947E-05 |
| 12 | -5.3183 | -6.7189E-03 | -2.4285E-03 | 1.7466E-03 | -4.5858E-04 | 6.0997E-05 | -4.0675E-06 | 1.0964E-07 |
| 13 | -0.1512 | -4.4153E-02 | 7.8862E-03 | -1.2337E-03 | 1.0332E-04 | -3.9068E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | 17 | mm | 0.136 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.06 | mm | 0.0245 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | 7.01 | mm | 0.0561 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -20.19 | mm | 0.162 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.65 | mm | 0.0372 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 9.86 | mm | 0.0789 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.85232). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
