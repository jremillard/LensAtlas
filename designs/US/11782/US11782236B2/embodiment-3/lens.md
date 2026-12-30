# Wide-angle lens, 6 elements, 3.462 mm, f/1.74

- lens: US11782236B2/embodiment-3
- source: US11782236B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.462
- f_number: 1.74
- half_field_deg: 48.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.462 mm at f/1.74, with a half field of
48.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.89 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.134 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.134 | air | printed place of the stop |
| 2 | -5.898 | 0.244 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -26.943 | 0.709 | air | 2 in the patent, asphere |
| 4 | 2.413 | 0.581 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -37.621 | 0.445 | air | 4 in the patent, asphere |
| 6 | -12.069 | 0.528 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -2.962 | 0.066 | air | 6 in the patent, asphere |
| 8 | -9.02 | 0.379 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | 8.984 | 0.327 | air | 8 in the patent, asphere |
| 10 | -5.78 | 1.197 | 1.5444 / 55.23 | 9 in the patent, element 5, asphere |
| 11 | -1.155 | 0.311 | air | 10 in the patent, asphere |
| 12 | 2.566 | 0.447 | 1.5385 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 0.827 | 0.76 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.395 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -87.466 | 9.1613E-02 | -1.5564E-02 | -4.3606E-03 | 9.7653E-03 | -6.0939E-03 | 1.9503E-03 | -2.4619E-04 |
| 3 | -33.666 | 1.7212E-01 | -8.3393E-02 | 1.5543E-01 | -2.8643E-01 | 3.9931E-01 | -3.5757E-01 | 1.9718E-01 |
| 4 | -1.6853 | 2.9163E-02 | -3.045E-02 | 1.1387E-01 | -2.7325E-01 | 4.1483E-01 | -3.9675E-01 | 2.3128E-01 |
| 5 | 99 | -2.4345E-02 | 4.0082E-03 | -3.6949E-02 | 9.5273E-02 | -1.4124E-01 | 1.307E-01 | -7.432E-02 |
| 6 | -1.9584 | -7.7E-03 | -9.9431E-03 | -1.5526E-01 | 6.0053E-01 | -1.1618E+00 | 1.2974E+00 | -8.5223E-01 |
| 7 | 1.5485 | 7.6614E-02 | -5.2601E-01 | 9.3859E-01 | -1.0506E+00 | 8.4826E-01 | -5.3176E-01 | 2.5063E-01 |
| 8 | 26.048 | -2.1679E-03 | -4.6256E-01 | 5.7131E-01 | -2.9629E-01 | -2.8648E-02 | 1.2426E-01 | -5.8936E-02 |
| 9 | 17.507 | -3.3907E-02 | -7.1441E-02 | 1.5148E-02 | 8.5513E-02 | -1.0979E-01 | 6.4138E-02 | -1.7779E-02 |
| 10 | -22.453 | -3.2826E-02 | 3.5904E-02 | -8.8968E-02 | 1.1839E-01 | -1.138E-01 | 7.4006E-02 | -2.8099E-02 |
| 11 | -3.5907 | -1.4656E-01 | 2.0415E-01 | -2.6228E-01 | 2.3284E-01 | -1.3643E-01 | 5.1137E-02 | -1.1543E-02 |
| 12 | -62.788 | -1.012E-01 | 6.3953E-02 | -3.6614E-02 | 1.5057E-02 | -4.0519E-03 | 6.9446E-04 | -7.2762E-05 |
| 13 | -4.4058 | -5.627E-02 | 2.5831E-02 | -9.304E-03 | 2.3009E-03 | -3.78E-04 | 4.0183E-05 | -2.6497E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.6502E-05 | 4.6034E-06 |
| 3 | -6.0583E-02 | 8.0372E-03 |
| 4 | -7.4608E-02 | 1.0257E-02 |
| 5 | 2.4345E-02 | -3.3656E-03 |
| 6 | 3.0146E-01 | -4.3556E-02 |
| 7 | -7.7435E-02 | 1.1457E-02 |
| 8 | 9.1916E-03 | 0 |
| 9 | 1.5467E-03 | 1.2188E-04 |
| 10 | 5.5444E-03 | -4.3998E-04 |
| 11 | 1.415E-03 | -7.2156E-05 |
| 12 | 4.2402E-06 | -1.0527E-07 |
| 13 | 9.8591E-08 | -1.5851E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.462 | mm | 0.0138 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.3 deg | 4 | mm | 0.08 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.91568): the printed height may be that of the image sensor,
  or a rounded field angle.
- Corrected on 2026-12-30: the stop is 0.89 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.134 leads there.
