# Wide-angle lens, 6 elements, 2.259 mm, f/2.2

- lens: US11808922B2/embodiment-3
- source: US11808922B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.259
- f_number: 2.2
- half_field_deg: 58.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 2.259 mm at f/2.2, with a half field of
58.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.557 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.836 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.836 | air | printed place of the stop |
| 2 | 78.432 | 0.279 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 1.808 | 0.48 | air | 2 in the patent, asphere |
| 4 | 2.505 | 0.868 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -2.139 | 0.171 | air | 4 in the patent, asphere |
| 6 | -10471.576 | 0.21 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 5.239 | 0.104 | air | 6 in the patent, asphere |
| 8 | 2.921 | 0.477 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 2.874 | 0.28 | air | 8 in the patent, asphere |
| 10 | 4.594 | 0.615 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.183 | 0.112 | air | 10 in the patent, asphere |
| 12 | 1.538 | 0.402 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | 0.689 | 0.636 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.456 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 181.98 | 4.0719E-01 | -5.1865E-01 | 6.0181E-01 | -5.2709E-01 | 2.7175E-01 | -7.4236E-02 | 8.7993E-03 |
| 3 | -0.42936 | 6.5614E-01 | -3.0491E-01 | -7.0741E-02 | 2.3917E+00 | -3.7155E+00 | 6.6838E-01 | 1.1076E+00 |
| 4 | -16.303 | 1.5329E-01 | -7.672E-02 | -9.8661E-01 | 5.3932E+00 | -1.8411E+01 | 3.253E+01 | -2.5225E+01 |
| 5 | -2.0692 | -1.8104E-01 | -5.9907E-01 | 2.2132E+00 | -4.99E+00 | 6.0944E+00 | -3.6849E+00 | 5.8984E-01 |
| 6 | -200 | 1.014E-02 | -1.1479E+00 | 1.9142E+00 | -1.2147E+00 | -1.0447E+00 | 1.8431E+00 | -6.2761E-01 |
| 7 | -200 | 1.8223E-01 | -6.9481E-01 | 7.837E-01 | -6.7007E-02 | -7.2315E-01 | 6.4939E-01 | -1.6504E-01 |
| 8 | -15.454 | -3.3288E-01 | 9.0483E-01 | -1.5398E+00 | 1.7332E+00 | -1.2137E+00 | 4.7893E-01 | -8.2451E-02 |
| 9 | -58.62 | -1.4117E-01 | -3.988E-01 | 1.0185E+00 | -1.2655E+00 | 9.2594E-01 | -3.5191E-01 | 5.2404E-02 |
| 10 | 3.2032 | 2.5018E-01 | -4.2154E-01 | 4.0239E-01 | -2.8572E-01 | 1.168E-01 | -2.385E-02 | 1.9053E-03 |
| 11 | -7.3428 | 2.7669E-01 | 1.1845E-02 | -2.2346E-01 | 1.6585E-01 | -5.8907E-02 | 1.0548E-02 | -7.538E-04 |
| 12 | -4.573 | -1.4157E-01 | 1.7768E-02 | -4.5427E-02 | 5.6833E-02 | -3.0897E-02 | 7.8086E-03 | -7.4372E-04 |
| 13 | -4.1269 | -9.7153E-02 | 1.5073E-02 | 6.9643E-03 | -5.2965E-03 | 1.4057E-03 | -1.7457E-04 | 8.5305E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.259 | mm | 0.00904 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.45 deg | 2.88 | mm | 0.0576 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.557 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.836 leads there. At half to two thirds of the field the
  light spot is now 2 micrometers (rms radius); before, it was 8.9.
