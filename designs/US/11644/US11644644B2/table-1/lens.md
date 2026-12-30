# Miniature camera lens, 3 elements, 1.939 mm, f/2.45

- lens: US11644644B2/table-1
- source: US11644644B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.939
- f_number: 2.45
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.939 mm at f/2.45, with a half field of
41.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.019 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.424 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.424 | air | printed place of the stop |
| 2 | 2.308 | 0.405 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -4.566 | 0.62 | air | 2 in the patent, asphere |
| 4 | -1.048 | 0.503 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -0.536 | 0.1 | air | 4 in the patent, asphere |
| 6 | 0.899 | 0.239 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 0.465 | 0.624 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.182 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.2587 | -7.8215E-01 | 1.9663E+01 | -3.3843E+02 | 3.2862E+03 | -1.928E+04 | 6.9534E+04 | -1.505E+05 |
| 3 | 70.634 | -8.5688E-01 | 2.6916E+01 | -5.8488E+02 | 8.0273E+03 | -7.1243E+04 | 4.1081E+05 | -1.4869E+06 |
| 4 | -2.4859 | -4.0915E-01 | 1.9288E+00 | -6.2157E+01 | 5.6035E+02 | -2.9282E+03 | 9.4371E+03 | -1.7644E+04 |
| 5 | -2.2686 | 8.996E-02 | -1.0761E+01 | 1.0489E+02 | -6.5753E+02 | 2.6224E+03 | -6.5884E+03 | 1.0022E+04 |
| 6 | -2.3923 | -1.068E+00 | 1.3857E+00 | -1.0792E+00 | 7.4759E-01 | -7.6779E-01 | 7.7212E-01 | -4.7724E-01 |
| 7 | -3.2972 | -6.6758E-01 | 1.0667E+00 | -1.3526E+00 | 1.344E+00 | -1.0078E+00 | 5.3199E-01 | -1.8148E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.7901E+05 | -8.9776E+04 |
| 3 | 3.0578E+06 | -2.709E+06 |
| 4 | 1.7571E+04 | -7.4441E+03 |
| 5 | -8.3281E+03 | 2.8777E+03 |
| 6 | 1.5399E-01 | -2.0039E-02 |
| 7 | 3.5288E-02 | -2.9379E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.939 | mm | 0.00776 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.7 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.019 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.424 leads there. At half to two thirds of the field the
  light spot is now 3.6 micrometers (rms radius); before, it was 8.7.
