# Miniature camera lens, 3 elements, 1.74 mm, f/2.42

- lens: US11573399B2/table-13
- source: US11573399B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.74
- f_number: 2.42
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.74 mm at f/2.42, with a half field of
44.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.015 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.355 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.355 | air | printed place of the stop |
| 2 | 1.631 | 0.34 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -9.783 | 0.361 | air | 2 in the patent, asphere |
| 4 | -1.247 | 0.302 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -3.939 | 0.24 | air | 4 in the patent, asphere |
| 6 | 0.442 | 0.37 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 0.541 | 0.848 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.25235 | 7.5841E-02 | -4.6561E+00 | 3.71E+01 | -1.9488E+02 | 6.1333E+02 | -1.1336E+03 | 9.5219E+02 |
| 3 | 300.39 | -5.3448E-01 | 1.892E+00 | 2.9824E+01 | -8.0255E+02 | 6.7747E+03 | -2.6082E+04 | 3.9635E+04 |
| 4 | 1.2833 | -3.8021E+00 | 6.1493E+01 | -9.4166E+02 | 1.0308E+04 | -7.7555E+04 | 3.8253E+05 | -1.1386E+06 |
| 5 | -1000 | -8.3152E+00 | 9.2106E+01 | -8.9354E+02 | 6.1741E+03 | -2.844E+04 | 8.3575E+04 | -1.473E+05 |
| 6 | -3.9549 | -1.4023E-01 | -3.1846E+00 | 1.2638E+01 | -2.6085E+01 | 3.343E+01 | -2.7347E+01 | 1.3887E+01 |
| 7 | -2.2862 | -7.9904E-01 | 5.0586E-01 | 1.2649E+00 | -3.7646E+00 | 4.7674E+00 | -3.5117E+00 | 1.5481E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 1.8009E+06 | -1.114E+06 |
| 5 | 1.3935E+05 | -5.3016E+04 |
| 6 | -3.9875E+00 | 4.9464E-01 |
| 7 | -3.7938E-01 | 3.9824E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.00696 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.7 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.015 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.355 leads there. At half to two thirds of the field the
  light spot is now 4.7 micrometers (rms radius); before, it was 13.
