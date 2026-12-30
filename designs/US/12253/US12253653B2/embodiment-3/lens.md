# Wide-angle lens, 4 elements, 1.84 mm, f/2.2

- lens: US12253653B2/embodiment-3
- source: US12253653B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.84
- f_number: 2.2
- half_field_deg: 49.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.84 mm at f/2.2, with a half field of 49.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.172 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.722 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.722 | air | printed place of the stop |
| 2 | 3.001 | 0.55 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | 1.686 | 0.158 | air | 2 in the patent, asphere |
| 4 | 5.705 | 1.397 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 5.161 | 0.044 | air | 4 in the patent, asphere |
| 6 | 1.263 | 1.151 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1.059 | 0.071 | air | 6 in the patent, asphere |
| 8 | 3.171 | 0.661 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.928 | 0.443 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.211 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -29.756 | 3.2859E-01 | 4.227E-01 | -6.2732E+00 | 3.1122E+01 | -8.6912E+01 | 1.4848E+02 | -1.532E+02 |
| 3 | -17.701 | 1.1276E+00 | -3.0322E+00 | 5.6117E+01 | -6.9836E+02 | 5.5819E+03 | -2.7353E+04 | 8.0421E+04 |
| 4 | 50.121 | 3.2249E-01 | -5.4361E+00 | 1.4158E+02 | -2.0991E+03 | 1.9311E+04 | -1.1061E+05 | 3.8147E+05 |
| 5 | -150.25 | 3.5648E-01 | -4.994E+00 | 1.7077E+01 | -3.723E+01 | 5.4706E+01 | -5.3688E+01 | 3.3821E+01 |
| 6 | -1.4712 | 3.251E-01 | -3.0089E+00 | 9.6885E+00 | -1.9412E+01 | 2.5183E+01 | -2.1121E+01 | 1.1042E+01 |
| 7 | -4.0245 | 4.6524E-01 | -1.5681E+00 | 3.5641E+00 | -6.1208E+00 | 6.983E+00 | -5.0569E+00 | 2.2337E+00 |
| 8 | -3.0398 | 5.1895E-02 | -1.231E+00 | 1.988E+00 | -2.4328E+00 | 2.3384E+00 | -1.507E+00 | 5.8756E-01 |
| 9 | -5.4918 | -1.0548E-01 | -2.22E-01 | 4.177E-01 | -3.6324E-01 | 1.896E-01 | -6.1794E-02 | 1.2318E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.7234E+01 | -2.0873E+01 |
| 3 | -1.2817E+05 | 8.352E+04 |
| 4 | -7.2097E+05 | 5.6806E+05 |
| 5 | -1.2447E+01 | 2.0657E+00 |
| 6 | -3.2658E+00 | 4.1654E-01 |
| 7 | -5.4892E-01 | 5.7572E-02 |
| 8 | -1.2391E-01 | 1.0784E-02 |
| 9 | -1.3763E-03 | 6.6134E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.00736 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.1 deg | 2.214 | mm | 0.0443 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.172 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.722 leads there.
