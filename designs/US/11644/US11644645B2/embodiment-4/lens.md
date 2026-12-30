# Wide-angle lens, 4 elements, 1.43 mm, f/2.2

- lens: US11644645B2/embodiment-4
- source: US11644645B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.43
- f_number: 2.2
- half_field_deg: 57.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
4 elements and 8 aspheric surfaces. The focal length is 1.43 mm at f/2.2, with a half field of 57.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.469 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.923 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.923 | air | printed place of the stop |
| 2 | -15.285 | 0.454 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.06 | 0.516 | air | 2 in the patent, asphere |
| 4 | 14.414 | 0.681 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 15.938 | 0.068 | air | 4 in the patent, asphere |
| 6 | 1.231 | 0.923 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.487 | 0.03 | air | 6 in the patent, asphere |
| 8 | 4.078 | 0.283 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.51 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.563 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -99 | 3.6795E-01 | -2.2904E-01 | -2.6071E-01 | 1.6155E+00 | -3.4295E+00 | 4.2642E+00 | -3.1714E+00 |
| 3 | 14.598 | 7.7136E-01 | -2.3005E+00 | 2.6594E+01 | -2.3152E+02 | 1.2413E+03 | -4.0201E+03 | 7.7157E+03 |
| 4 | -99 | -2.1387E-01 | -5.1409E+00 | 1.774E+02 | -3.8356E+03 | 4.9176E+04 | -3.8601E+05 | 1.809E+06 |
| 5 | 90.249 | -1.3076E+00 | 1.452E+00 | 1.769E+01 | -2.4699E+02 | 1.4138E+03 | -4.642E+03 | 9.0039E+03 |
| 6 | -7.5744 | -5.0815E-01 | 3.4283E+00 | -1.8444E+01 | 6.1569E+01 | -1.3516E+02 | 1.7721E+02 | -1.1449E+02 |
| 7 | -2.4032 | 2.503E+00 | -1.7806E+01 | 8.1379E+01 | -2.414E+02 | 4.647E+02 | -5.797E+02 | 4.5274E+02 |
| 8 | 8.9129 | 5.7145E-01 | -6.5203E+00 | 2.5767E+01 | -6.3384E+01 | 9.5862E+01 | -8.9502E+01 | 5.0789E+01 |
| 9 | -5.7097 | -1.8057E-01 | 4.3057E-02 | -5.031E-02 | 1.1516E-02 | 8.434E-02 | -9.7236E-02 | 4.6025E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.3026E+00 | -2.2639E-01 |
| 3 | -8.0363E+03 | 3.4665E+03 |
| 4 | -4.6531E+06 | 5.0817E+06 |
| 5 | -9.5889E+03 | 4.3146E+03 |
| 6 | 8.4702E+00 | 1.9585E+01 |
| 7 | -2.0121E+02 | 3.8834E+01 |
| 8 | -1.6214E+01 | 2.2567E+00 |
| 9 | -1.0268E-02 | 8.8857E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.43 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.4 deg | 1.815 | mm | 0.0363 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.469 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.923 leads there.
