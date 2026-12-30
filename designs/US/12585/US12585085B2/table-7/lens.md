# Miniature camera lens, 7 elements

- lens: US12585085B2/table-7
- source: US12585085B2
- example: Table 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 1.66
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical camera lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 4.89 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5925 | air | 0 in the patent, stop |
| 2 | 2.0808 | 0.894 | 1.5 / 81.56 | 1 in the patent, element 1, asphere |
| 3 | 6.2602 | 0.1931 | air | 2 in the patent, asphere |
| 4 | 6.3988 | 0.2519 | 1.67 / 19.25 | 3 in the patent, element 2, asphere |
| 5 | 5.0168 | 0.2628 | air | 4 in the patent, asphere |
| 6 | 500 | 0.4612 | 1.54 / 56.05 | 5 in the patent, element 3, asphere |
| 7 | -9.1806 | 0.1894 | air | 6 in the patent, asphere |
| 8 | 25.2848 | 0.2539 | 1.67 / 19.25 | 7 in the patent, element 4, asphere |
| 9 | 10.6065 | 0.5043 | air | 8 in the patent, asphere |
| 10 | -6.7351 | 0.551 | 1.57 / 37.31 | 9 in the patent, element 5, asphere |
| 11 | 11.2243 | 0.0455 | air | 10 in the patent, asphere |
| 12 | 1.4919 | 0.4079 | 1.54 / 56.05 | 11 in the patent, element 6, asphere |
| 13 | 5.3152 | 0.9542 | air | 12 in the patent, asphere |
| 14 | -392.3672 | 0.3156 | 1.54 / 55.65 | 13 in the patent, element 7, asphere |
| 15 | 2.2764 | 0.3039 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2824 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0093 | -4.0336E-03 | 3.7352E-02 | -2.0137E-01 | 6.7647E-01 | -1.4992E+00 | 2.277E+00 | -2.4261E+00 |
| 3 | -0.3701 | -1.3089E-02 | -3.7106E-02 | 2.4404E-01 | -9.7902E-01 | 2.5773E+00 | -4.6541E+00 | 5.9325E+00 |
| 4 | 0.5829 | -4.4854E-02 | 3.7536E-02 | -2.9341E-01 | 1.496E+00 | -4.855E+00 | 1.0784E+01 | -1.6859E+01 |
| 5 | -0.367 | -1.8007E-02 | -1.2054E-01 | 1.1579E+00 | -6.6774E+00 | 2.5253E+01 | -6.5255E+01 | 1.1863E+02 |
| 6 | 0 | 2.0556E-03 | -1.0904E-02 | -5.568E-02 | 2.312E-01 | -4.4765E-01 | 7.5897E-02 | 1.6426E+00 |
| 7 | 0 | 2.3778E-02 | -2.7331E-01 | 1.4418E+00 | -5.2947E+00 | 1.3503E+01 | -2.4568E+01 | 3.2383E+01 |
| 8 | 0 | -4.7544E-02 | -6.6518E-02 | 7.4301E-02 | 2.0797E-01 | -9.9669E-01 | 1.9079E+00 | -2.0559E+00 |
| 9 | 0 | -3.8597E-02 | -5.9819E-02 | 1.3013E-01 | -2.0169E-01 | 2.3443E-01 | -2.0501E-01 | 1.3326E-01 |
| 10 | 6.7032 | 4.9116E-02 | -7.2803E-02 | 3.5351E-02 | 1.2307E-01 | -3.9054E-01 | 5.899E-01 | -5.7085E-01 |
| 11 | 0 | -2.3279E-01 | 1.1038E-01 | 1.4509E-01 | -3.8666E-01 | 4.561E-01 | -3.4992E-01 | 1.8905E-01 |
| 12 | -1 | -1.497E-01 | 9.1208E-02 | -7.9189E-02 | 5.394E-02 | -2.6329E-02 | 8.8937E-03 | -2.0817E-03 |
| 13 | -81.0124 | 2.5133E-01 | -3.0601E-01 | 2.2186E-01 | -1.124E-01 | 4.085E-02 | -1.0833E-02 | 2.1171E-03 |
| 14 | 0 | -1.2807E-01 | 3.0841E-02 | 7.2687E-03 | -5.2344E-03 | 1.0993E-03 | -7.7169E-05 | -1.0879E-05 |
| 15 | -1 | -1.4011E-01 | 5.4521E-02 | -1.755E-02 | 5.4142E-03 | -1.5103E-03 | 3.2938E-04 | -5.2303E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 1.8333E+00 | -9.812E-01 | 3.6637E-01 | -9.22E-02 | 1.4621E-02 | -1.2738E-03 | 4.2924E-05 |
| 3 | -5.4219E+00 | 3.5668E+00 | -1.675E+00 | 5.4792E-01 | -1.1866E-01 | 1.5298E-02 | -8.8916E-04 |
| 4 | 1.8814E+01 | -1.5035E+01 | 8.5272E+00 | -3.3468E+00 | 8.6324E-01 | -1.3147E-01 | 8.9458E-03 |
| 5 | -1.5413E+02 | 1.4369E+02 | -9.5314E+01 | 4.3888E+01 | -1.3329E+01 | 2.4003E+00 | -1.9407E-01 |
| 6 | -4.1951E+00 | 5.6144E+00 | -4.722E+00 | 2.5765E+00 | -8.8757E-01 | 1.7562E-01 | -1.5209E-02 |
| 7 | -3.1143E+01 | 2.1813E+01 | -1.0988E+01 | 3.8719E+00 | -9.0451E-01 | 1.2569E-01 | -7.8527E-03 |
| 8 | 1.1733E+00 | -7.8485E-02 | -4.0596E-01 | 3.2197E-01 | -1.2205E-01 | 2.4216E-02 | -2.0203E-03 |
| 9 | -6.3186E-02 | 2.1318E-02 | -4.8981E-03 | 7.0809E-04 | -5.5241E-05 | 1.5781E-06 | 0 |
| 10 | 3.8073E-01 | -1.7918E-01 | 5.9463E-02 | -1.3616E-02 | 2.0461E-03 | -1.8136E-04 | 7.1767E-06 |
| 11 | -7.3785E-02 | 2.0881E-02 | -4.2369E-03 | 5.9949E-04 | -5.6063E-05 | 3.11E-06 | -7.7411E-08 |
| 12 | 3.4172E-04 | -3.9576E-05 | 3.2106E-06 | -1.7777E-07 | 6.3508E-09 | -1.302E-10 | 1.1347E-12 |
| 13 | -3.0572E-04 | 3.2473E-05 | -2.5023E-06 | 1.3604E-07 | -4.9483E-09 | 1.0813E-10 | -1.0741E-12 |
| 14 | 3.2857E-06 | -3.9552E-07 | 2.8661E-08 | -1.3372E-09 | 3.9554E-11 | -6.7856E-13 | 5.1613E-15 |
| 15 | 5.942E-06 | -4.8093E-07 | 2.7479E-08 | -1.0827E-09 | 2.7989E-11 | -4.2732E-13 | 2.9207E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0317 | printed | text of the example in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.2824 | mm | 0.098 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: the table gives 4.914 mm and the patent prints 4.89. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
