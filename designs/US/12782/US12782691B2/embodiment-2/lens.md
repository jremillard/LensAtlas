# Miniature camera lens, 6 elements, 3.003 mm, f/2.49

- lens: US12782691B2/embodiment-2
- source: US12782691B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.003
- f_number: 2.49
- half_field_deg: 36.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 11 aspheric surfaces. The focal length is 3.003 mm at f/2.49, with a
half field of 36.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.425 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.027 | air | stop in the patent, stop |
| 2 | 520.032 | 0.141 | 1.5584 / 54.16 | 1 in the patent, element 1, asphere |
| 3 | 2.587 | 0.084 | air | 2 in the patent, asphere |
| 4 | 2.171 | 1.031 | 1.6635 / 20.95 | 3 in the patent, element 2, asphere |
| 5 | 1.366 | 0.012 | air | 4 in the patent, asphere |
| 6 | 1.333 | 0.499 | 1.5444 / 51.24 | 5 in the patent, element 3, asphere |
| 7 | 7.982 | 0.178 | air | 6 in the patent, asphere |
| 8 | 2.505 | 2.557 | 1.9 / 40 | 7 in the patent, element 4, asphere |
| 9 | infinity | 0.08 | air | 8 in the patent |
| 10 | 7.915 | 0.228 | 1.6499 / 21.26 | 9 in the patent, element 5, asphere |
| 11 | 3.941 | 0.034 | air | 10 in the patent, asphere |
| 12 | 0.908 | 0.374 | 1.5444 / 55.81 | 11 in the patent, element 6, asphere |
| 13 | 0.838 | 0.424 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.566 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 665120 | 4.3593E-01 | -3.8671E-01 | -5.0259E-01 | 1.0651E+01 | -5.2544E+01 | 1.4794E+02 | -2.4676E+02 |
| 3 | -36.491 | 4.997E-01 | -4.7121E-01 | 8.1972E-02 | 1.7634E+01 | -1.3555E+02 | 5.5746E+02 | -1.3347E+03 |
| 4 | -16.973 | -4.7206E-02 | 2.439E-01 | -5.4805E+00 | 5.2869E+01 | -2.9432E+02 | 1.0093E+03 | -2.1093E+03 |
| 5 | -6.3305 | -2.3044E-01 | 1.6888E+00 | -9.263E+00 | 3.2916E+01 | -7.8011E+01 | 1.214E+02 | -1.1788E+02 |
| 6 | -10.375 | -1.4793E-01 | 1.6838E+00 | -9.0728E+00 | 3.0913E+01 | -7.0222E+01 | 1.0448E+02 | -9.6415E+01 |
| 7 | -721.19 | -3.6025E-01 | 3.6714E-02 | 1.286E+00 | -5.7538E+00 | 1.3458E+01 | -1.8758E+01 | 1.5436E+01 |
| 8 | -22.47 | -4.624E-02 | -2.648E-03 | -3.9408E-02 | 1.1325E-01 | -1.8775E-01 | 1.2303E-01 | 3.391E-02 |
| 10 | -205.47 | 7.2349E-01 | -1.5369E+00 | 1.8758E+00 | -1.6776E+00 | 1.1442E+00 | -5.7554E-01 | 1.9596E-01 |
| 11 | 3.2411 | 8.967E-01 | -1.9342E+00 | 2.1355E+00 | -1.4948E+00 | 6.9625E-01 | -2.1863E-01 | 4.5163E-02 |
| 12 | -1.7408 | -1.2768E-01 | -2.4242E-03 | -1.8904E-01 | 4.0173E-01 | -3.5191E-01 | 1.6473E-01 | -4.3022E-02 |
| 13 | -4.8965 | 1.6036E-01 | -5.1154E-01 | 6.2308E-01 | -4.5503E-01 | 2.1274E-01 | -6.4715E-02 | 1.2485E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.1468E+02 | -6.3889E+01 |
| 3 | 1.7062E+03 | -8.406E+02 |
| 4 | 2.4297E+03 | -1.1422E+03 |
| 5 | 6.386E+01 | -1.4541E+01 |
| 6 | 4.9505E+01 | -1.0702E+01 |
| 7 | -6.7675E+00 | 1.2107E+00 |
| 8 | -7.8093E-02 | 2.6303E-02 |
| 10 | -3.9539E-02 | 3.5255E-03 |
| 11 | -5.6073E-03 | 3.1851E-04 |
| 12 | 5.9006E-03 | -3.3038E-04 |
| 13 | -1.391E-03 | 6.8016E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.003 | mm | 0.012 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.638 | mm | 0.0371 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.34 | mm | 0.0907 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.851 | mm | 0.0228 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.769 | mm | 0.0222 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.237 | mm | 0.0979 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 22.445 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.425 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -12.3569): patent f5 is about 1% off the printed nd
  (values apparently computed at 550 nm).
