# Wide-angle lens, 5 elements, 0.642 mm, f/1.8

- lens: US12791830B2/embodiment-3
- source: US12791830B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.642
- f_number: 1.8
- half_field_deg: 97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 8 aspheric surfaces. The focal length is 0.642 mm at f/1.8, with a half field of 97
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.748 behind surface 7, as printed in the patent. The patent counts it from the front of the
  first lens: 4.474 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -4.474 | air | printed place of the stop |
| 2 | 6.881 | 0.041 | 2.0371 / 61.68 | 1 in the patent, element 1 |
| 3 | 1.886 | 0.846 | air | 2 in the patent |
| 4 | 1.151 | 0.251 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 0.604 | 1.652 | air | 4 in the patent, asphere |
| 6 | -5.853 | 0.936 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -1.467 | 0.654 | air | 6 in the patent, asphere |
| 8 | 3.196 | 0.526 | 1.6613 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | 1.065 | 0 | air | 8 in the patent, asphere |
| 10 | 1.065 | 1.107 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.593 | 1.316 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5233 / 54.52 | 11 in the patent |
| 13 | infinity | 0.131 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.0353 | 1.8704E-01 | -2.1132E-01 | 4.0142E-01 | -5.835E-01 | 4.2784E-01 | -1.7345E-01 | 4.024E-02 |
| 5 | -1.7361 | 8.6073E-01 | -6.376E-01 | 8.563E-01 | -2.8713E+00 | 4.1012E+00 | -2.9435E+00 | 1.1486E+00 |
| 6 | 12.317 | 3.4403E-02 | -6.7779E-02 | 1.866E-01 | -2.8726E-01 | 2.2606E-01 | -7.4052E-02 | -5.4785E-03 |
| 7 | -4.3726 | -7.6727E-03 | -8.9239E-03 | 7.7673E-02 | -2.0506E-01 | 2.8341E-01 | -2.2538E-01 | 1.0432E-01 |
| 8 | -9.3377 | 3.4453E-01 | 8.9329E-02 | -5.1147E+00 | 3.6884E+01 | -1.7401E+02 | 5.6008E+02 | -1.1727E+03 |
| 9 | -0.14016 | 1.2694E+00 | -1.2498E+00 | -2.9917E+00 | 2.1731E+01 | -9.8074E+01 | 3.083E+02 | -5.6756E+02 |
| 10 | -0.14016 | 1.2694E+00 | -1.2498E+00 | -2.9917E+00 | 2.1731E+01 | -9.8074E+01 | 3.083E+02 | -5.6756E+02 |
| 11 | -2.0931 | 1.0438E-01 | -5.8558E-01 | 4.6533E+00 | -2.095E+01 | 5.9941E+01 | -1.1065E+02 | 1.2951E+02 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -5.0363E-03 | 2.6445E-04 |
| 5 | -2.3259E-01 | 1.906E-02 |
| 6 | 9.218E-03 | -1.6436E-03 |
| 7 | -2.6455E-02 | 2.7801E-03 |
| 8 | 1.4271E+03 | -7.5746E+02 |
| 9 | 5.4754E+02 | -2.1929E+02 |
| 10 | 5.4754E+02 | -2.1929E+02 |
| 11 | -8.7937E+01 | 2.6606E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.642 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.509 | mm | 0.0201 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.78 | mm | 0.0222 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.704 | mm | 0.0216 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.656 | mm | 0.0212 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.37 | mm | 0.011 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 1.382 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element3` (calculated 2.72855), `f_element4` (calculated -2.67849):
  patent's focal lengths of high-dispersion (nd 1.66) elements differ about 0.7-1% from the printed
  nd (apparently computed at the stated 550 nm).
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
- Corrected on 2026-12-30: the stop is 0.748 behind surface 7; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the third and the
  fourth lens, and the printed distance of 4.474 leads there. At half to two thirds of the field the
  light spot is now 16 micrometers (rms radius); before, the light did not get through.
