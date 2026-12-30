# Wide-angle lens, 6 elements, 2.883 mm, f/2.15

- lens: US11906704B2/embodiment-2
- source: US11906704B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.883
- f_number: 2.15
- half_field_deg: 54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.883 mm at f/2.15, with a half field
of 54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.93 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.294 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.294 | air | printed place of the stop |
| 2 | -3.955 | 0.364 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | -8.272 | 0.73 | air | 2 in the patent, asphere |
| 4 | 1.594 | 0.257 | 1.6501 / 21.44 | 3 in the patent, element 2, asphere |
| 5 | 1.762 | 0.331 | air | 4 in the patent, asphere |
| 6 | 4.126 | 0.706 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1.938 | 0.289 | air | 6 in the patent, asphere |
| 8 | 18.73 | 0.259 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 4.735 | 0.769 | air | 8 in the patent, asphere |
| 10 | -1.932 | 0.75 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -0.852 | 0.242 | air | 10 in the patent, asphere |
| 12 | 2.148 | 0.3 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | 0.774 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.168 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.7382 | 1.4559E-01 | -6.3671E-02 | 2.8021E-02 | -9.4846E-03 | 2.0877E-03 | -2.6238E-04 | 1.4571E-05 |
| 3 | 28.265 | 1.7707E-01 | -5.3552E-02 | 1.6339E-02 | 7.8331E-03 | -9.5114E-03 | 3.3545E-03 | -3.0642E-04 |
| 4 | 0.28256 | 6.0313E-02 | -3.9893E-02 | 3.9372E-02 | -5.9066E-02 | -9.3573E-02 | 2.1258E-01 | -2.0282E-01 |
| 5 | 3.1922 | 1.5637E-02 | -3.6604E-02 | -2.2277E-01 | 1.0494E+00 | -3.326E+00 | 4.7674E+00 | -3.1087E+00 |
| 6 | 19.699 | -4.8347E-02 | -5.127E-02 | -4.3857E-02 | 2.4573E-01 | -8.8943E-01 | 1.2617E+00 | -6.735E-01 |
| 7 | 1.2541 | -9.5765E-02 | 9.2951E-02 | -9.0276E-02 | -1.1997E-01 | 4.5857E-01 | -5.4374E-01 | 2.4196E-01 |
| 8 | 99.846 | -2.8762E-01 | 1.925E-01 | -1.8929E-01 | 1.8445E-01 | -1.604E-01 | 1.1734E-01 | -3.6102E-02 |
| 9 | -85.416 | -9.2648E-02 | 1.1327E-02 | 1.1425E-01 | -1.9979E-01 | 1.9073E-01 | -1.0816E-01 | 3.5136E-02 |
| 10 | -6.7094 | -1.0851E-01 | 8.2901E-02 | -3.5736E-02 | 6.3883E-02 | -7.5849E-02 | 4.6726E-02 | -1.6065E-02 |
| 11 | -4.0045 | -2.2602E-01 | 2.7001E-01 | -3.0108E-01 | 2.7502E-01 | -1.715E-01 | 7.0945E-02 | -1.8472E-02 |
| 12 | -12.975 | -1.701E-01 | 5.6778E-02 | 6.2218E-03 | -3.3308E-02 | 2.377E-02 | -8.84E-03 | 1.796E-03 |
| 13 | -4.1502 | -1.2671E-01 | 7.9966E-02 | -3.7824E-02 | 1.2425E-02 | -2.7809E-03 | 4.1175E-04 | -3.8533E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 4.8964E-04 | 0 |
| 9 | -5.0681E-03 | 0 |
| 10 | 2.9466E-03 | -2.247E-04 |
| 11 | 2.7009E-03 | -1.6743E-04 |
| 12 | -1.6893E-04 | 4.073E-06 |
| 13 | 2.0638E-06 | -4.8124E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.883 | mm | 0.0115 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.0 deg | 3.711 | mm | 0.0742 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.93 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.294 leads there.
