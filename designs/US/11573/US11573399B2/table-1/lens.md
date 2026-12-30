# Miniature camera lens, 3 elements, 1.751 mm, f/2.42

- lens: US11573399B2/table-1
- source: US11573399B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.751
- f_number: 2.42
- half_field_deg: 44.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.751 mm at f/2.42, with a half field of
44.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.014 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.34 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.34 | air | printed place of the stop |
| 2 | 1.738 | 0.326 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -6.194 | 0.412 | air | 2 in the patent, asphere |
| 4 | -0.909 | 0.276 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -2.567 | 0.149 | air | 4 in the patent, asphere |
| 6 | 0.464 | 0.365 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 0.672 | 0.95 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -22.34 | 3.004E-01 | -3.1452E+00 | 2.1153E+01 | -1.4623E+02 | 6.4949E+02 | -1.6026E+03 | 1.6198E+03 |
| 3 | 14.656 | -1.9037E-01 | -7.3486E+00 | 1.1777E+02 | -1.0663E+03 | 5.8817E+03 | -1.9989E+04 | 3.2547E+04 |
| 4 | -1.2769 | -2.8279E+00 | 5.0599E+01 | -9.0817E+02 | 1.0398E+04 | -7.7977E+04 | 3.8083E+05 | -1.1344E+06 |
| 5 | -10.094 | -7.9762E+00 | 9.0252E+01 | -8.9293E+02 | 6.1822E+03 | -2.8427E+04 | 8.358E+04 | -1.4733E+05 |
| 6 | -6.0898 | -1.3695E-01 | -3.1551E+00 | 1.2645E+01 | -2.6083E+01 | 3.343E+01 | -2.7349E+01 | 1.3885E+01 |
| 7 | -2.0213 | -8.5511E-01 | 5.0741E-01 | 1.2697E+00 | -3.7611E+00 | 4.7684E+00 | -3.5119E+00 | 1.5478E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 1.8425E+06 | -1.2404E+06 |
| 5 | 1.393E+05 | -5.3383E+04 |
| 6 | -3.9882E+00 | 4.9544E-01 |
| 7 | -3.7947E-01 | 3.9889E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.751 | mm | 0.007 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.4 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.014 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.34 leads there. At half to two thirds of the field the
  light spot is now 2.9 micrometers (rms radius); before, it was 22.
