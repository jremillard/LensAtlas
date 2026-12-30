# Wide-angle lens, 4 elements, 1.217 mm, f/2.05

- lens: US11467373B2/embodiment-2
- source: US11467373B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.217
- f_number: 2.05
- half_field_deg: 52.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.217 mm at f/2.05, with a half field of 52.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.311 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.679 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.679 | air | printed place of the stop |
| 2 | 1.816 | 0.368 | 1.6153 / 25.94 | 1 in the patent, element 1, asphere |
| 3 | 0.558 | 0.309 | air | 2 in the patent, asphere |
| 4 | 5.493 | 0.485 | 1.5346 / 55.69 | 3 in the patent, element 2, asphere |
| 5 | 82.84 | 0.056 | air | 4 in the patent, asphere |
| 6 | 0.601 | 0.739 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | -0.62 | 0.037 | air | 6 in the patent, asphere |
| 8 | 3.378 | 0.231 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.564 | 0.33 | air | 8 in the patent, asphere |
| 10 | infinity | 0.61 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.19 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -33.638 | 1.2039E+00 | -6.5444E+00 | 6.0213E+01 | -5.1269E+02 | 3.288E+03 | -1.403E+04 | 3.6601E+04 |
| 3 | -9.5611 | 6.9613E+00 | -4.0468E+01 | 1.1726E+03 | -2.9757E+04 | 4.6063E+05 | -4.1769E+06 | 2.293E+07 |
| 4 | -943.34 | 3.8571E-01 | 3.0435E+00 | -2.8862E+02 | 7.485E+03 | -1.012E+05 | 8.1043E+05 | -4.0924E+06 |
| 5 | 638.25 | -5.0576E+00 | 3.2222E+01 | -2.2791E+02 | 1.2449E+03 | -4.7393E+03 | 1.2024E+04 | -1.9961E+04 |
| 6 | -9.583 | 1.5268E-01 | -1.6595E+00 | 1.4149E+01 | -6.5597E+01 | 2.1629E+02 | -4.9357E+02 | 6.6666E+02 |
| 7 | -1.3905 | 2.6447E+00 | -2.0448E+01 | 1.1331E+02 | -4.2618E+02 | 1.1654E+03 | -2.2728E+03 | 2.887E+03 |
| 8 | -326.72 | 3.5218E-01 | -2.6369E+01 | 2.1418E+02 | -9.892E+02 | 2.9952E+03 | -6.0644E+03 | 7.8529E+03 |
| 9 | -0.85224 | -4.0071E+00 | 1.5617E+01 | -4.8404E+01 | 1.1354E+02 | -1.982E+02 | 2.4558E+02 | -2.0006E+02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.2397E+04 | 3.143E+04 |
| 3 | -7.3203E+07 | 1.0916E+08 |
| 4 | 1.2853E+07 | -1.9479E+07 |
| 5 | 1.8672E+04 | -3.9747E+03 |
| 6 | -4.5069E+02 | 1.0749E+02 |
| 7 | -2.1037E+03 | 6.7645E+02 |
| 8 | -5.8058E+03 | 1.8468E+03 |
| 9 | 9.4973E+01 | -1.9712E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.217 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.2 deg | 1.26 | mm | 0.0252 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 1.52264): the printed height may be that of the image sensor,
  or a rounded field angle.
- Corrected on 2026-12-30: the stop is 0.311 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.679 leads there. At half to two thirds of the field the
  light spot is now 4.7 micrometers (rms radius); before, it was 41.
