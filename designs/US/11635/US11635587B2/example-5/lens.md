# Miniature camera lens, 7 elements, 4.03 mm, f/1.6

- lens: US11635587B2/example-5
- source: US11635587B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 1.6
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
seven lenses of +--+0+, +--+-+-, +---+- or +--++- refractive powers". It has 7 elements and 14
aspheric surfaces. The focal length is 4.03 mm at f/1.6, with a half field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.43 | air | stop |
| 2 | 1.8567 | 0.7203 | 1.544 / 55.86 | element 1, asphere |
| 3 | 6.8455 | 0.03 | air | asphere |
| 4 | 4.7091 | 0.22 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.6151 | 0.4753 | air | asphere |
| 6 | -15.0000 | 0.22 | 1.614 / 25.58 | element 3, asphere |
| 7 | -27.0000 | 0.0322 | air | asphere |
| 8 | 11.5529 | 0.4088 | 1.535 / 55.66 | element 4, asphere |
| 9 | 14.1023 | 0.2893 | air | asphere |
| 10 | 5.0048 | 0.2771 | 1.614 / 25.58 | element 5, asphere |
| 11 | 2.4466 | 0.0968 | air | asphere |
| 12 | 2.2586 | 0.5485 | 1.535 / 55.66 | element 6, asphere |
| 13 | -3.1015 | 0.3621 | air | asphere |
| 14 | 12.8981 | 0.4249 | 1.535 / 55.66 | element 7, asphere |
| 15 | 1.2975 | 0.25 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.4905 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.833886E-03 | -4.913779E-03 | 8.183591E-03 | -9.315407E-03 | 2.146906E-03 | 7.102429E-04 | -7.206665E-04 | 0 | 0 |
| 3 | 0 | -8.732262E-02 | 2.125968E-02 | -3.183371E-02 | 1.604416E-01 | -2.114603E-01 | 1.128806E-01 | -2.195085E-02 | 0 | 0 |
| 4 | 4.917624 | -8.391951E-02 | -4.338536E-02 | 6.500831E-02 | 1.254239E-01 | -2.309702E-01 | 1.328762E-01 | -2.547925E-02 | 0 | 0 |
| 5 | -0.7134696 | 2.383373E-02 | -1.79439E-01 | 3.92672E-01 | -4.722582E-01 | 3.523238E-01 | -1.585439E-01 | 3.302828E-02 | 0 | 0 |
| 6 | 0 | 4.534082E-02 | -1.709044E-01 | 1.394566E-01 | -1.737128E-01 | 8.701916E-02 | -1.44819E-02 | 0 | 0 | 0 |
| 7 | 0 | 1.260953E-01 | -3.974138E-01 | 8.386378E-01 | -1.228592E+00 | 9.466144E-01 | -3.62748E-01 | 5.497897E-02 | 0 | 0 |
| 8 | 0 | 1.041465E-02 | -2.514462E-01 | 6.823617E-01 | -8.869848E-01 | 5.854609E-01 | -1.794432E-01 | 1.827354E-02 | 0 | 0 |
| 9 | 0 | -1.272472E-01 | 1.256989E-01 | -2.795687E-01 | 3.702332E-01 | -2.677071E-01 | 1.0634E-01 | -1.756361E-02 | 0 | 0 |
| 10 | 0 | -1.784512E-01 | 2.741462E-01 | -2.662603E-01 | 1.288454E-01 | -4.686733E-02 | 3.244916E-02 | -2.391384E-02 | 8.778938E-03 | -1.169001E-03 |
| 11 | 0 | -3.018977E-01 | 1.730977E-01 | 1.27898E-01 | -3.690414E-01 | 3.434772E-01 | -1.775737E-01 | 5.386579E-02 | -8.925843E-03 | 6.214357E-04 |
| 12 | -8.023641 | 4.712374E-02 | -1.842467E-01 | 2.796696E-01 | -2.629667E-01 | 1.367791E-01 | -4.116458E-02 | 7.410592E-03 | -7.711494E-04 | 3.695013E-05 |
| 13 | -4.197578 | 2.27182E-01 | -1.876279E-01 | 1.427401E-01 | -1.125943E-01 | 5.869267E-02 | -1.7982E-02 | 3.164421E-03 | -2.981245E-04 | 1.173055E-05 |
| 14 | 0 | -2.710808E-01 | 1.93039E-01 | -1.135356E-01 | 5.918396E-02 | -2.161968E-02 | 4.964981E-03 | -6.819151E-04 | 5.12327E-05 | -1.630996E-06 |
| 15 | -6.2352 | -1.485719E-01 | 1.071019E-01 | -5.878938E-02 | 2.254368E-02 | -5.775004E-03 | 9.6126E-04 | -1.000091E-04 | 5.936511E-06 | -1.545203E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6 deg | 3.15 | mm | 0.063 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
