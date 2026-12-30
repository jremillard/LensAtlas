# Camera lens, 6 elements, 11.6 mm, f/2.23

- lens: US11892605B2/table-13
- source: US11892605B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.6
- f_number: 2.23
- half_field_deg: 32.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 11.6 mm at f/2.23, with a half field of 32.44
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.17 behind surface 9, as printed in the patent. The patent counts it from the front of the
  first lens: 3.892 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.892 | air | printed place of the stop |
| 2 | 8.306 | 0.89 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -25.146 | 0.718 | air | 2 in the patent, asphere |
| 4 | 6.706 | 0.35 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 3.606 | 0.74 | air | 4 in the patent, asphere |
| 6 | -17.28 | 0.57 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -14.557 | 0.03 | air | 6 in the patent, asphere |
| 8 | 11.371 | 0.424 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 11.5 | 0.558 | air | 8 in the patent, asphere |
| 10 | 11.46 | 0.624 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -12.058 | 5.623 | air | 10 in the patent, asphere |
| 12 | -13.353 | 2.376 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 9.605 | 1.193 | air | 12 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.1084 | -5.9182E-04 | 1.6412E-05 | -2.9967E-05 | 9.2372E-06 | -1.6765E-06 | 1.8541E-07 | -1.2219E-08 |
| 3 | -6.572 | 3.1421E-03 | -5.5803E-04 | 8.5897E-05 | -8.4413E-06 | 1.7716E-07 | 7.7892E-08 | -1.0541E-08 |
| 4 | -5.9269 | -1.0401E-02 | -5.0886E-04 | -1.6404E-04 | 2.4207E-04 | -9.9605E-05 | 2.3056E-05 | -3.1242E-06 |
| 5 | -3.4561 | -6.8107E-03 | -7.2057E-04 | -2.3155E-04 | 3.2835E-04 | -1.3165E-04 | 2.7903E-05 | -3.2313E-06 |
| 6 | 42.992 | 4.4968E-03 | -3.2943E-03 | 1.1877E-03 | -4.177E-04 | 1.5888E-04 | -5.2952E-05 | 1.0896E-05 |
| 7 | 27.136 | -1.5651E-03 | -7.3109E-03 | 4.472E-03 | -1.4014E-03 | 2.2433E-04 | -1.3724E-05 | -7.2894E-07 |
| 8 | -22.591 | -5.8346E-03 | 6.1115E-04 | 4.7016E-04 | 3.1241E-04 | -3.0958E-04 | 9.9435E-05 | -1.5932E-05 |
| 9 | 1.3878 | -1.2953E-02 | 6.1871E-03 | -2.8499E-03 | 1.3063E-03 | -4.0878E-04 | 7.7882E-05 | -8.3655E-06 |
| 10 | -1.0709 | -1.0076E-02 | 1.4902E-03 | -4.1279E-04 | 4.1478E-05 | 4.6956E-05 | -2.304E-05 | 4.8382E-06 |
| 11 | 11.528 | -1.1137E-03 | 4.5159E-04 | -5.7643E-04 | 3.5561E-04 | -1.2818E-04 | 2.988E-05 | -4.3005E-06 |
| 12 | -6.5493 | -4.6164E-03 | 1.3537E-04 | -1.1308E-06 | -2.3894E-07 | 2.5291E-08 | -8.4301E-10 | 9.1646E-12 |
| 13 | -1.6691 | -3.0076E-03 | 1.0178E-04 | -1.8895E-06 | -1.7842E-08 | 1.3526E-09 | -2.0283E-11 | 1.2134E-13 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.4946E-10 | -7.0513E-12 |
| 3 | 5.7909E-10 | -1.2297E-11 |
| 4 | 2.3029E-07 | -7.1604E-09 |
| 5 | 1.8756E-07 | -4.0365E-09 |
| 6 | -1.1643E-06 | 4.9796E-08 |
| 7 | 1.3682E-07 | -4.742E-09 |
| 8 | 1.2959E-06 | -4.285E-08 |
| 9 | 4.4097E-07 | -7.7479E-09 |
| 10 | -4.8982E-07 | 1.9397E-08 |
| 11 | 3.5365E-07 | -1.2704E-08 |
| 12 | 0 | 0 |
| 13 | -2.624E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.6 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.44 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 7.67878): chief ray with the printed data lands at 7.68 mm at
  32.44 deg against nominal IH 7.500; the other embodiments agree with the same conic convention.
- Corrected on 2026-12-30: the stop is 0.17 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the fourth and the
  fifth lens, and the printed distance of 3.892 leads there. At half to two thirds of the field the
  light spot is now 36 micrometers (rms radius); before, it was 255.
