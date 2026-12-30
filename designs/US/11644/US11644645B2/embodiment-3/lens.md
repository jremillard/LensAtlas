# Wide-angle lens, 4 elements, 1.429 mm, f/2.2

- lens: US11644645B2/embodiment-3
- source: US11644645B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.429
- f_number: 2.2
- half_field_deg: 57.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
4 elements and 8 aspheric surfaces. The focal length is 1.429 mm at f/2.2, with a half field of 57.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.565 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.968 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.968 | air | printed place of the stop |
| 2 | -8.838 | 0.403 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 4.017 | 0.664 | air | 2 in the patent, asphere |
| 4 | -10.801 | 0.51 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -11.939 | 0.102 | air | 4 in the patent, asphere |
| 6 | 1.231 | 0.915 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.726 | 0.183 | air | 6 in the patent, asphere |
| 8 | 6.418 | 0.283 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.803 | 0.322 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.437 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 44.977 | 4.1408E-01 | -1.3888E-01 | -9.279E-01 | 3.5145E+00 | -6.4819E+00 | 7.2107E+00 | -4.848E+00 |
| 3 | 17.651 | 6E-01 | 8.1925E-01 | -7.0663E+00 | 9.0283E+00 | 9.7309E+01 | -5.0778E+02 | 1.0874E+03 |
| 4 | 93.149 | -5.9616E-01 | 5.1958E+00 | -1.4084E+02 | 1.6612E+03 | -1.0384E+04 | 2.471E+04 | 4.9075E+04 |
| 5 | -239.41 | -1.1651E+00 | -2.2039E+00 | 5.5324E+01 | -5.6476E+02 | 3.2967E+03 | -1.1869E+04 | 2.5852E+04 |
| 6 | -6.5256 | -2.4566E-01 | 4.126E-01 | -2.015E-01 | -6.587E+00 | 2.6909E+01 | -5.4341E+01 | 6.3242E+01 |
| 7 | -1.8564 | 1.19E+00 | -5.0444E+00 | 1.7113E+01 | -4.4094E+01 | 7.7994E+01 | -9.2523E+01 | 7.0949E+01 |
| 8 | 33.343 | 5.2193E-01 | -4.7314E+00 | 1.2792E+01 | -1.9994E+01 | 1.1315E+01 | 1.3496E+01 | -2.6586E+01 |
| 9 | -1.1202 | -7.9908E-01 | 3.9634E-01 | 5.5918E-01 | -1.6419E+00 | 1.9237E+00 | -1.2585E+00 | 4.7459E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.8148E+00 | -2.9005E-01 |
| 3 | -1.1179E+03 | 4.4791E+02 |
| 4 | -3.7931E+05 | 5.8522E+05 |
| 5 | -3.1209E+04 | 1.5972E+04 |
| 6 | -3.927E+01 | 9.9555E+00 |
| 7 | -3.1892E+01 | 6.3976E+00 |
| 8 | 1.6488E+01 | -3.6798E+00 |
| 9 | -9.6312E-02 | 8.1393E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.429 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.4 deg | 1.815 | mm | 0.0363 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.565 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.968 leads there.
