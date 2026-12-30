# Wide-angle lens, 4 elements, 1.209 mm, f/2.05

- lens: US11467373B2/embodiment-3
- source: US11467373B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.209
- f_number: 2.05
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.209 mm at f/2.05, with a half field of 50.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.358 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.567 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.567 | air | printed place of the stop |
| 2 | 13.294 | 0.209 | 1.6153 / 25.94 | 1 in the patent, element 1, asphere |
| 3 | 1.905 | 0.412 | air | 2 in the patent, asphere |
| 4 | 2.605 | 0.614 | 1.5346 / 55.69 | 3 in the patent, element 2, asphere |
| 5 | 36690810 | 0.049 | air | 4 in the patent, asphere |
| 6 | 0.876 | 0.509 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | -0.868 | 0.05 | air | 6 in the patent, asphere |
| 8 | 1.147 | 0.25 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.458 | 0.23 | air | 8 in the patent, asphere |
| 10 | infinity | 0.61 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.098 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 329.71 | 1.9178E+00 | -8.4887E+00 | 6.5423E+01 | -5.1123E+02 | 3.2804E+03 | -1.4104E+04 | 3.6713E+04 |
| 3 | 5.8712 | 3.5456E+00 | -4.7637E+01 | 1.4443E+03 | -3.1037E+04 | 4.5099E+05 | -4.1743E+06 | 2.3263E+07 |
| 4 | -4.6678 | 1.1475E-01 | 3.7821E-01 | -2.7644E+02 | 7.5441E+03 | -1.012E+05 | 8.039E+05 | -3.949E+06 |
| 5 | 199.41 | -4.7264E+00 | 3.2884E+01 | -2.29E+02 | 1.237E+03 | -4.7369E+03 | 1.2082E+04 | -1.974E+04 |
| 6 | -18.017 | -2.3246E-01 | -1.0199E+00 | 1.4055E+01 | -6.664E+01 | 2.1406E+02 | -5.0027E+02 | 6.6328E+02 |
| 7 | -0.33852 | 1.9899E+00 | -1.799E+01 | 1.103E+02 | -4.2798E+02 | 1.169E+03 | -2.2694E+03 | 2.8842E+03 |
| 8 | -21.326 | -2.6402E-02 | -2.6822E+01 | 2.1452E+02 | -9.8951E+02 | 2.9957E+03 | -6.062E+03 | 7.854E+03 |
| 9 | -1.1037 | -4.2477E+00 | 1.5783E+01 | -4.8141E+01 | 1.136E+02 | -1.9871E+02 | 2.453E+02 | -1.9979E+02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.1693E+04 | 3.0059E+04 |
| 3 | -7.0486E+07 | 8.8943E+07 |
| 4 | 1.1305E+07 | -1.4431E+07 |
| 5 | 1.884E+04 | -7.5443E+03 |
| 6 | -4.3142E+02 | 1.4607E+02 |
| 7 | -2.1171E+03 | 6.951E+02 |
| 8 | -5.808E+03 | 1.8424E+03 |
| 9 | 9.5575E+01 | -2.019E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.209 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.5 deg | 1.26 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.358 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.567 leads there.
