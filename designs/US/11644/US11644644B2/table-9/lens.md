# Miniature camera lens, 3 elements, 1.897 mm, f/2.45

- lens: US11644644B2/table-9
- source: US11644644B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.897
- f_number: 2.45
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.897 mm at f/2.45, with a half field of
42.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.028 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.557 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.557 | air | printed place of the stop |
| 2 | 2.167 | 0.529 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -4.021 | 0.534 | air | 2 in the patent, asphere |
| 4 | -1.886 | 0.606 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -0.664 | 0.242 | air | 4 in the patent, asphere |
| 6 | 1.874 | 0.276 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 0.632 | 0.328 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.162 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 8.4921 | -7.041E-01 | 1.8404E+01 | -3.3256E+02 | 3.2786E+03 | -1.9308E+04 | 6.9539E+04 | -1.5028E+05 |
| 3 | 93.341 | -6.6947E-01 | 2.8361E+01 | -6.0166E+02 | 8.1069E+03 | -7.0804E+04 | 4.1004E+05 | -1.5068E+06 |
| 4 | 1.8734 | -5.8085E-01 | 3.579E+00 | -6.629E+01 | 5.5956E+02 | -2.9141E+03 | 9.5106E+03 | -1.7808E+04 |
| 5 | -0.96775 | 2.9722E-01 | -9.9659E+00 | 1.0371E+02 | -6.5817E+02 | 2.6232E+03 | -6.5874E+03 | 1.0017E+04 |
| 6 | -41.116 | -1.1442E+00 | 1.4215E+00 | -1.0577E+00 | 7.5537E-01 | -7.598E-01 | 7.6406E-01 | -4.7855E-01 |
| 7 | -4.8549 | -6.7796E-01 | 1.0556E+00 | -1.3505E+00 | 1.3444E+00 | -1.0084E+00 | 5.3154E-01 | -1.815E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.791E+05 | -9.0599E+04 |
| 3 | 2.9898E+06 | -1.7594E+06 |
| 4 | 1.6726E+04 | -5.5395E+03 |
| 5 | -8.343E+03 | 2.9107E+03 |
| 6 | 1.5422E-01 | -1.9717E-02 |
| 7 | 3.5776E-02 | -3.0859E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.897 | mm | 0.00759 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.2 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.028 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.557 leads there. At half to two thirds of the field the
  light spot is now 5.1 micrometers (rms radius); before, it was 61.
