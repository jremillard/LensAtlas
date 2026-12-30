# Miniature camera lens, 5 elements, 3.81 mm, f/1.82

- lens: US11561377B2/table-5
- source: US11561377B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.81
- f_number: 1.82
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/1.82, with a
half field of 40.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.3163 behind surface 1, as printed in the patent.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3484 | 0.6048 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.6575 | 0.0764 | air | asphere |
| 3 | 173.5061 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.3119 | 0.298 | air | asphere |
| 5 | 25.6000 | 0.3774 | 1.55 / 56.1 | element 3, asphere |
| 6 | -24.0714 | 0.5322 | air | asphere |
| 7 | -17.5436 | 0.5272 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6861 | 0.4982 | air | asphere |
| 9 | -2.4231 | 0.3077 | 1.54 / 55.9 | element 5, asphere |
| 10 | 2.4302 | 0.3118 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3862 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.5277E-04 | 4.0251E-02 | -2.8176E-01 | 1.395E+00 | -4.2787E+00 | 8.0953E+00 | -9.2453E+00 | 5.8308E+00 | -1.5733E+00 |
| 2 | 0 | -1.2946E-01 | 7.8419E-02 | 8.8623E-01 | -5.5905E+00 | 1.9089E+01 | -3.9758E+01 | 4.8932E+01 | -3.2461E+01 | 8.8553E+00 |
| 3 | 0 | -1.5884E-01 | 3.6276E-01 | 2.4753E-01 | -1.6648E+00 | 7.9149E-02 | 1.2187E+01 | -3.0826E+01 | 3.2599E+01 | -1.3131E+01 |
| 4 | 0 | -5.9769E-02 | 5.0301E-01 | -1.9084E+00 | 1.2482E+01 | -5.5298E+01 | 1.476E+02 | -2.313E+02 | 1.9699E+02 | -7.0045E+01 |
| 5 | 0 | -2.3099E-01 | 4.0594E-02 | 7.1942E-03 | -2.7095E+00 | 1.6866E+01 | -5.3646E+01 | 9.4417E+01 | -8.8015E+01 | 3.4224E+01 |
| 6 | 0 | -1.6896E-01 | 2.9641E-02 | -4.6758E-01 | 1.8642E+00 | -4.6883E+00 | 7.3094E+00 | -6.8331E+00 | 3.4817E+00 | -7.1961E-01 |
| 7 | 0 | 1.3048E-02 | -1.0652E-01 | 1.643E-01 | -2.197E-01 | 2.0778E-01 | -1.4012E-01 | 6.0861E-02 | -1.4368E-02 | 1.3741E-03 |
| 8 | -1.894 | 9.5468E-02 | -1.2468E-01 | 1.177E-01 | -2.7769E-02 | -2.4893E-02 | 2.0312E-02 | -6.3052E-03 | 9.369E-04 | -5.5208E-05 |
| 9 | 0 | -1.0204E-01 | -2.6643E-02 | 1.239E-01 | -8.4142E-02 | 2.9892E-02 | -6.4433E-03 | 8.5562E-04 | -6.5028E-05 | 2.1851E-06 |
| 10 | -1 | -2.3592E-01 | 1.5524E-01 | -8.4021E-02 | 3.4757E-02 | -1.0474E-02 | 2.1648E-03 | -2.8871E-04 | 2.2387E-05 | -7.6493E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0519 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 3.813 mm and the rays meet; with
  the printed ones it is 3.765 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
