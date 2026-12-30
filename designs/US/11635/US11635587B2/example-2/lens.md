# Miniature camera lens, 7 elements, 6 mm, f/1.85

- lens: US11635587B2/example-2
- source: US11635587B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.85
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
seven lenses of +--+0+, +--+-+-, +---+- or +--++- refractive powers". It has 7 elements and 14
aspheric surfaces. The focal length is 6 mm at f/1.85, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7346 | air | stop |
| 2 | 2.0991 | 0.9006 | 1.544 / 55.86 | element 1, asphere |
| 3 | 7.7551 | 0.0877 | air | asphere |
| 4 | 14.2730 | 0.3 | 1.671 / 19.24 | element 2, asphere |
| 5 | 5.6046 | 0.4632 | air | asphere |
| 6 | 17.2323 | 0.3024 | 1.671 / 19.24 | element 3, asphere |
| 7 | 14.6493 | 0.3266 | air | asphere |
| 8 | -15.2860 | 0.5154 | 1.544 / 55.86 | element 4, asphere |
| 9 | -5.6101 | 0.2071 | air | asphere |
| 10 | -7.7429 | 0.35 | 1.614 / 25.58 | element 5, asphere |
| 11 | -13.3466 | 0.4727 | air | asphere |
| 12 | 4.3358 | 0.4936 | 1.535 / 55.66 | element 6, asphere |
| 13 | 26.3323 | 0.8144 | air | asphere |
| 14 | -46.2684 | 0.4885 | 1.535 / 55.66 | element 7, asphere |
| 15 | 2.4126 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.3733 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.659805E-03 | 3.98468E-02 | -8.600588E-02 | 1.160771E-01 | -9.941662E-02 | 5.436623E-02 | -1.84082E-02 | 3.520965E-03 | -2.922635E-04 |
| 3 | 0 | -2.115791E-02 | -6.92493E-03 | 6.110782E-02 | -1.03878E-01 | 1.016046E-01 | -6.193053E-02 | 2.308273E-02 | -4.798549E-03 | 4.228235E-04 |
| 4 | 0 | -2.394471E-02 | 1.566713E-02 | 4.911377E-02 | -1.107711E-01 | 1.233596E-01 | -8.244983E-02 | 3.327145E-02 | -7.414933E-03 | 6.973783E-04 |
| 5 | 0 | 6.776405E-04 | 6.732392E-03 | 8.270538E-02 | -2.261395E-01 | 3.36744E-01 | -3.042983E-01 | 1.664197E-01 | -5.053824E-02 | 6.597329E-03 |
| 6 | 0 | -3.401783E-02 | -7.323921E-02 | 1.925657E-01 | -3.216354E-01 | 3.491313E-01 | -2.500637E-01 | 1.142403E-01 | -3.004843E-02 | 3.468647E-03 |
| 7 | 0 | -3.150289E-02 | -3.76494E-02 | 5.750398E-02 | -4.624596E-02 | 1.42959E-02 | 6.285879E-03 | -6.722787E-03 | 2.128183E-03 | -2.40254E-04 |
| 8 | 0 | 2.276415E-02 | -1.005609E-01 | 1.310412E-01 | -1.130312E-01 | 6.447965E-02 | -2.267655E-02 | 4.684227E-03 | -5.206481E-04 | 2.396016E-05 |
| 9 | 0 | 9.660862E-02 | -2.078428E-01 | 1.938508E-01 | -1.154473E-01 | 4.604788E-02 | -1.176352E-02 | 1.818205E-03 | -1.540798E-04 | 5.47E-06 |
| 10 | 0 | 1.181149E-01 | -2.250105E-01 | 1.806097E-01 | -8.531582E-02 | 2.614711E-02 | -5.263986E-03 | 6.700304E-04 | -4.870267E-05 | 1.534326E-06 |
| 11 | 15.75631 | 3.742618E-02 | -1.094823E-01 | 8.767225E-02 | -3.790016E-02 | 1.021021E-02 | -1.756486E-03 | 1.869092E-04 | -1.117287E-05 | 2.861525E-07 |
| 12 | 0 | 7.230874E-03 | -3.384261E-02 | 1.737918E-02 | -6.283319E-03 | 1.581934E-03 | -2.679972E-04 | 2.864472E-05 | -1.709518E-06 | 4.286808E-08 |
| 13 | 0 | 3.385297E-02 | -1.796568E-02 | 3.902453E-03 | -6.720338E-04 | 9.416346E-05 | -1.043472E-05 | 8.337239E-07 | -3.927643E-08 | 7.78379E-10 |
| 14 | 0 | -1.222202E-01 | 6.226629E-02 | -1.789503E-02 | 3.067764E-03 | -3.254921E-04 | 2.170097E-05 | -8.883978E-07 | 2.045422E-08 | -2.030599E-10 |
| 15 | -12.34749 | -5.749816E-02 | 2.176425E-02 | -4.977587E-03 | 6.70894E-04 | -5.386425E-05 | 2.455177E-06 | -5.285235E-08 | 1.014102E-10 | 9.9276E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
