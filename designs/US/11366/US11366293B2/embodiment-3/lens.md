# Wide-angle lens, 4 elements, 1.028 mm, f/2.2

- lens: US11366293B2/embodiment-3
- source: US11366293B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.028
- f_number: 2.2
- half_field_deg: 51.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.028 mm at f/2.2, with a half field of 51.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.199 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.384 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.384 | air | printed place of the stop |
| 2 | 1.38 | 0.185 | 1.6153 / 25.94 | 1 in the patent, element 1, asphere |
| 3 | 0.722 | 0.212 | air | 2 in the patent, asphere |
| 4 | 7.819 | 0.891 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 0.784 | 0.055 | air | 4 in the patent, asphere |
| 6 | 0.406 | 0.898 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.552 | 0.163 | air | 6 in the patent, asphere |
| 8 | -0.32 | 0.264 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -0.491 | 0.191 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.37 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.3632 | 2.1631E+00 | -5.8074E+00 | 4.0311E+01 | -1.6475E+02 | 6.4018E+02 | -1.0059E+03 | 5.8045E+02 |
| 3 | 3.5889 | 3.8727E+00 | -4.2551E+01 | 1.2466E+03 | -2.4601E+04 | 3.055E+05 | -2.0938E+06 | 6.6523E+06 |
| 4 | 200 | -2.0944E-01 | 2.4306E+01 | -2.3808E+02 | -6.3885E+02 | -6.9991E+03 | 3.4394E+05 | 4.5423E+06 |
| 5 | -45.637 | -3.3813E+00 | 1.22E+01 | -4.218E+01 | 9.8839E+01 | -1.3125E+02 | 7.1796E+01 | 7.2419E+00 |
| 6 | -6.4884 | -7.2053E-02 | -7.6077E-01 | 3.4132E+00 | -1.0891E+01 | 2.0747E+01 | -1.9491E+01 | 6.578E+00 |
| 7 | -1.3311 | 1.4559E+00 | -4.2723E+00 | 1.1058E+01 | -2.79E+01 | 4.668E+01 | -4.0854E+01 | 1.4413E+01 |
| 8 | -2.0544 | -1.1405E+00 | 1.0351E+01 | -3.5011E+01 | 6.5333E+01 | -7.2233E+01 | 4.3952E+01 | -1.1202E+01 |
| 9 | -3.2669 | -1.2455E+00 | 6.8536E+00 | -1.2908E+01 | 1.2589E+01 | -6.8701E+00 | 1.9614E+00 | -2.087E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.3409E+03 | 6.4641E+03 |
| 3 | 4.3762E+06 | -6.9402E+07 |
| 4 | 1.2099E+07 | -1.1056E+09 |
| 5 | 5.5914E+00 | 1.2036E+01 |
| 6 | 2.0895E-01 | -6.0878E-03 |
| 7 | -1.1864E-01 | -2.0229E-01 |
| 8 | 1.904E-02 | 3.4971E-02 |
| 9 | 2.1115E-03 | -5.0077E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.028 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.2 deg | 1.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.199 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.384 leads there.
