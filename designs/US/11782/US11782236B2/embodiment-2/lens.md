# Wide-angle lens, 6 elements, 3.464 mm, f/1.74

- lens: US11782236B2/embodiment-2
- source: US11782236B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.464
- f_number: 1.74
- half_field_deg: 48.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.464 mm at f/1.74, with a half field of
48.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.843 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.073 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.073 | air | printed place of the stop |
| 2 | -5.661 | 0.23 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -8.199 | 0.66 | air | 2 in the patent, asphere |
| 4 | 2.446 | 0.478 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 32.411 | 0.464 | air | 4 in the patent, asphere |
| 6 | -12.42 | 0.517 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -3.242 | 0.063 | air | 6 in the patent, asphere |
| 8 | -10.381 | 0.399 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | 5.943 | 0.133 | air | 8 in the patent, asphere |
| 10 | -14.969 | 1.671 | 1.5444 / 55.23 | 9 in the patent, element 5, asphere |
| 11 | -0.749 | 0.033 | air | 10 in the patent, asphere |
| 12 | 9.294 | 0.526 | 1.5385 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 0.666 | 0.76 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.454 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -32.079 | 9.5206E-02 | -3.2156E-02 | 1.8834E-02 | -7.2032E-03 | 9.5447E-04 | 5.4723E-04 | -2.5407E-04 |
| 3 | -79.579 | 1.2956E-01 | -6.2448E-02 | 1.0776E-01 | -1.5792E-01 | 1.7707E-01 | -1.3327E-01 | 6.3782E-02 |
| 4 | -1.4459 | 3.8152E-02 | -1.4701E-02 | 2.599E-02 | 5.7083E-02 | -3.2796E-01 | 6.2865E-01 | -6.1704E-01 |
| 5 | 99 | -1.3164E-02 | 3.0408E-03 | -3.7601E-02 | 1.2748E-01 | -2.5616E-01 | 3.2937E-01 | -2.6405E-01 |
| 6 | 75.419 | -2.4112E-02 | 1.9872E-02 | -3.3039E-01 | 9.5295E-01 | -1.4936E+00 | 1.2914E+00 | -5.662E-01 |
| 7 | 3.1781 | -1.2923E-02 | -1.0027E-01 | -5.2127E-01 | 1.7213E+00 | -2.2759E+00 | 1.5727E+00 | -5.5576E-01 |
| 8 | 31.855 | -1.1266E-01 | 1.0938E-01 | -1.1319E+00 | 2.5931E+00 | -2.9177E+00 | 1.7897E+00 | -5.677E-01 |
| 9 | -28.273 | -1.3205E-01 | 3.1879E-01 | -7.6168E-01 | 1.0219E+00 | -8.4886E-01 | 4.5182E-01 | -1.4856E-01 |
| 10 | -21.983 | -1.0739E-01 | 2.3689E-01 | -3.3166E-01 | 2.0695E-01 | -2.9874E-02 | -2.6509E-02 | 1.4352E-02 |
| 11 | -4.1867 | -1.4985E-01 | 1.5898E-01 | -1.5483E-01 | 1.1015E-01 | -5.4341E-02 | 1.8107E-02 | -3.7567E-03 |
| 12 | -92.543 | -5.4612E-02 | 1.916E-02 | -1.8087E-02 | 1.1816E-02 | -4.3793E-03 | 9.5876E-04 | -1.2262E-04 |
| 13 | -4.6332 | -3.2794E-02 | 8.1891E-03 | -2.1642E-03 | 5.4584E-04 | -1.0891E-04 | 1.4482E-05 | -1.1801E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.2453E-05 | -6.7245E-07 |
| 3 | -1.733E-02 | 2.035E-03 |
| 4 | 3.1208E-01 | -6.4438E-02 |
| 5 | 1.2096E-01 | -2.3779E-02 |
| 6 | 6.8939E-02 | 1.6684E-02 |
| 7 | 7.175E-02 | 3.7222E-03 |
| 8 | 7.266E-02 | 0 |
| 9 | 2.719E-02 | -2.0922E-03 |
| 10 | -2.8043E-03 | 2.0147E-04 |
| 11 | 4.2885E-04 | -2.0415E-05 |
| 12 | 8.4656E-06 | -2.4399E-07 |
| 13 | 5.3288E-08 | -1.0216E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.464 | mm | 0.0139 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.3 deg | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.843 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.073 leads there.
