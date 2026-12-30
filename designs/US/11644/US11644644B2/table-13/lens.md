# Miniature camera lens, 3 elements, 1.919 mm, f/2.45

- lens: US11644644B2/table-13
- source: US11644644B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.919
- f_number: 2.45
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.919 mm at f/2.45, with a half field of
42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.064 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.435 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.435 | air | printed place of the stop |
| 2 | 2.445 | 0.371 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -6.304 | 0.655 | air | 2 in the patent, asphere |
| 4 | -1.196 | 0.536 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -0.503 | 0.054 | air | 4 in the patent, asphere |
| 6 | 0.881 | 0.224 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 0.438 | 0.629 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.263 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 8.4794 | -8.2047E-01 | 1.9428E+01 | -3.357E+02 | 3.2835E+03 | -1.9302E+04 | 6.9529E+04 | -1.5037E+05 |
| 3 | 111.92 | -9.9694E-01 | 3.0961E+01 | -6.1536E+02 | 8.0637E+03 | -7.0918E+04 | 4.1109E+05 | -1.4907E+06 |
| 4 | -0.88805 | -2.5192E-01 | 2.6243E+00 | -6.2254E+01 | 5.5868E+02 | -2.9329E+03 | 9.4261E+03 | -1.767E+04 |
| 5 | -2.4191 | 1.4969E-01 | -1.0876E+01 | 1.0509E+02 | -6.5672E+02 | 2.6222E+03 | -6.5918E+03 | 1.0016E+04 |
| 6 | -1.9603 | -1.0573E+00 | 1.3831E+00 | -1.0898E+00 | 7.4793E-01 | -7.632E-01 | 7.7348E-01 | -4.7805E-01 |
| 7 | -3.3184 | -6.4581E-01 | 1.0544E+00 | -1.3477E+00 | 1.3447E+00 | -1.009E+00 | 5.316E-01 | -1.8112E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.7931E+05 | -9.0635E+04 |
| 3 | 3.0369E+06 | -2.6345E+06 |
| 4 | 1.7569E+04 | -7.1115E+03 |
| 5 | -8.33E+03 | 2.8979E+03 |
| 6 | 1.5327E-01 | -1.9787E-02 |
| 7 | 3.5502E-02 | -3.0381E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.919 | mm | 0.00768 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.0 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.064 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.435 leads there.
