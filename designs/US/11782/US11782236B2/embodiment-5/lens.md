# Wide-angle lens, 6 elements, 3.51 mm, f/1.74

- lens: US11782236B2/embodiment-5
- source: US11782236B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 1.74
- half_field_deg: 48.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.51 mm at f/1.74, with a half field of
48.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.856 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.103 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.103 | air | printed place of the stop |
| 2 | -19.685 | 0.247 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 733.848 | 0.674 | air | 2 in the patent, asphere |
| 4 | 2.531 | 0.543 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 3406.508 | 0.487 | air | 4 in the patent, asphere |
| 6 | -8.578 | 0.507 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -3.423 | 0.034 | air | 6 in the patent, asphere |
| 8 | -8.66 | 0.406 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | 6.561 | 0.132 | air | 8 in the patent, asphere |
| 10 | -13.458 | 1.351 | 1.5444 / 55.23 | 9 in the patent, element 5, asphere |
| 11 | -0.814 | 0.098 | air | 10 in the patent, asphere |
| 12 | 23.766 | 0.554 | 1.5385 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 0.816 | 0.76 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.536 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 93.128 | 1.0005E-01 | -4.7676E-02 | 5.6032E-02 | -5.3284E-02 | 3.4497E-02 | -1.4233E-02 | 3.591E-03 |
| 3 | -34.281 | 1.0667E-01 | 5.6082E-02 | -2.447E-01 | 5.1399E-01 | -6.4813E-01 | 5.1384E-01 | -2.4852E-01 |
| 4 | -1.512 | 6.5424E-02 | -2.455E-01 | 1.0575E+00 | -2.7183E+00 | 4.4251E+00 | -4.5703E+00 | 2.8925E+00 |
| 5 | -98.951 | 3.4465E-03 | -1.8553E-01 | 1.0296E+00 | -3.2507E+00 | 6.2038E+00 | -7.305E+00 | 5.1807E+00 |
| 6 | 49.915 | -2.1281E-02 | 1.5651E-01 | -9.3109E-01 | 2.3396E+00 | -3.1738E+00 | 2.0883E+00 | -2.0881E-01 |
| 7 | 3.693 | 6.8675E-02 | -4.931E-01 | 3.9661E-01 | 6.8028E-02 | 2.2629E-01 | -1.2085E+00 | 1.3908E+00 |
| 8 | 28.985 | -1.2781E-01 | 3.3895E-01 | -2.6593E+00 | 6.6779E+00 | -8.6949E+00 | 6.4781E+00 | -2.7504E+00 |
| 9 | -93.959 | -1.0109E-01 | 2.7689E-01 | -9.0668E-01 | 1.4258E+00 | -1.3174E+00 | 7.6081E-01 | -2.6796E-01 |
| 10 | 39.636 | -9.4292E-02 | 2.6146E-01 | -5.2962E-01 | 4.6998E-01 | -1.8904E-01 | 2.4449E-02 | 5.9724E-03 |
| 11 | -3.4433 | -6.6012E-02 | -2.7055E-02 | 8.7652E-02 | -9.7677E-02 | 5.9827E-02 | -2.0324E-02 | 3.8442E-03 |
| 12 | -40.61 | -2.7624E-02 | -4.5355E-02 | 4.1646E-02 | -1.7726E-02 | 4.4041E-03 | -6.6158E-04 | 5.899E-05 |
| 13 | -4.9299 | -4.7451E-02 | 1.3148E-02 | -2.1748E-03 | 1.1847E-04 | 2.1551E-05 | -4.9383E-06 | 4.3336E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.1146E-04 | 3.1023E-05 |
| 3 | 6.7167E-02 | -7.8121E-03 |
| 4 | -1.0183E+00 | 1.5119E-01 |
| 5 | -2.0266E+00 | 3.3454E-01 |
| 6 | -4.969E-01 | 1.9584E-01 |
| 7 | -6.785E-01 | 1.2535E-01 |
| 8 | 6.1488E-01 | -5.5994E-02 |
| 9 | 5.2361E-02 | -4.3344E-03 |
| 10 | -2.266E-03 | 2.0604E-04 |
| 11 | -3.8108E-04 | 1.5476E-05 |
| 12 | -2.8708E-06 | 5.8632E-08 |
| 13 | -1.8395E-08 | 3.0611E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.2 deg | 4 | mm | 0.08 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.856 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.103 leads there.
