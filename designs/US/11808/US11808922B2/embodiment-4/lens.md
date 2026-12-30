# Wide-angle lens, 6 elements, 2.259 mm, f/2.2

- lens: US11808922B2/embodiment-4
- source: US11808922B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.259
- f_number: 2.2
- half_field_deg: 58.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 2.259 mm at f/2.2, with a half field of
58.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.526 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.748 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.748 | air | printed place of the stop |
| 2 | 21.054 | 0.222 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 2.078 | 0.479 | air | 2 in the patent, asphere |
| 4 | 3.02 | 0.773 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.996 | 0.129 | air | 4 in the patent, asphere |
| 6 | -225.579 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 3.999 | 0.168 | air | 6 in the patent, asphere |
| 8 | 2.921 | 0.469 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 2.874 | 0.279 | air | 8 in the patent, asphere |
| 10 | 4.908 | 0.596 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.028 | 0.155 | air | 10 in the patent, asphere |
| 12 | 1.507 | 0.369 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | 0.642 | 0.597 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.424 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -200 | 5.0178E-01 | -6.1116E-01 | 6.1985E-01 | -3.3102E-01 | -1.6978E-01 | 2.6011E-01 | -7.578E-02 |
| 3 | -0.11395 | 7.348E-01 | -3.15E-01 | -8.2781E-01 | 5.8228E+00 | -1.0468E+01 | 4.5229E+00 | 1.6316E+00 |
| 4 | -21.363 | 1.2933E-01 | 1.5782E-02 | -1.5205E+00 | 8.1308E+00 | -2.8939E+01 | 5.4219E+01 | -4.3506E+01 |
| 5 | -2.6115 | -1.5216E-01 | -6.674E-01 | 2.6089E+00 | -6.2788E+00 | 7.4588E+00 | -3.6973E+00 | -2.6994E-02 |
| 6 | -200 | -9.6941E-02 | -7.5157E-01 | 1.3251E+00 | -9.2433E-02 | -4.0042E+00 | 5.8617E+00 | -2.4445E+00 |
| 7 | -200 | 1.8818E-01 | -9.1264E-01 | 1.8511E+00 | -2.4085E+00 | 1.9624E+00 | -9.4432E-01 | 2.3345E-01 |
| 8 | -15.454 | -3.3288E-01 | 9.0483E-01 | -1.5398E+00 | 1.7332E+00 | -1.2137E+00 | 4.7893E-01 | -8.2451E-02 |
| 9 | -58.62 | -1.4117E-01 | -3.988E-01 | 1.0185E+00 | -1.2655E+00 | 9.2594E-01 | -3.5191E-01 | 5.2404E-02 |
| 10 | 3.492 | 2.6515E-01 | -3.9602E-01 | 3.5401E-01 | -2.4373E-01 | 9.3333E-02 | -1.6977E-02 | 1.1434E-03 |
| 11 | -5.9283 | 2.9328E-01 | 6.8693E-02 | -3.1439E-01 | 2.2293E-01 | -7.7206E-02 | 1.3475E-02 | -9.3418E-04 |
| 12 | -4.197 | -1.203E-01 | -4.4724E-03 | -3.9263E-02 | 5.538E-02 | -2.8909E-02 | 6.956E-03 | -6.3491E-04 |
| 13 | -3.9391 | -8.5903E-02 | -2.0386E-03 | 1.7769E-02 | -8.7059E-03 | 1.951E-03 | -2.1553E-04 | 9.6461E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.259 | mm | 0.00904 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.45 deg | 2.88 | mm | 0.0576 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.526 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.748 leads there. At half to two thirds of the field the
  light spot is now 1.2 micrometers (rms radius); before, it was 5.8.
