# Wide-angle lens, 4 elements, 1.99 mm, f/2.2

- lens: US12253653B2/table-1
- source: US12253653B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 2.2
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.99 mm at f/2.2, with a half field of 48
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.198 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.676 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.676 | air | printed place of the stop |
| 2 | 2.628 | 0.478 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | 1.752 | 0.196 | air | 2 in the patent, asphere |
| 4 | 5.303 | 1.458 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 2.277 | 0.023 | air | 4 in the patent, asphere |
| 6 | 1.144 | 1.092 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.845 | 0.13 | air | 6 in the patent, asphere |
| 8 | 5.064 | 0.573 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.85 | 0.443 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.268 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -32.95 | 3.6906E-01 | 4.5495E-01 | -6.3045E+00 | 3.1072E+01 | -8.6933E+01 | 1.4858E+02 | -1.53E+02 |
| 3 | -24.753 | 1.1901E+00 | -3.5429E+00 | 5.5772E+01 | -6.9578E+02 | 5.5816E+03 | -2.7385E+04 | 8.0307E+04 |
| 4 | 35.607 | 3.4399E-01 | -5.9408E+00 | 1.4171E+02 | -2.0958E+03 | 1.932E+04 | -1.1063E+05 | 3.8129E+05 |
| 5 | -39.553 | 3.1155E-01 | -4.9562E+00 | 1.7092E+01 | -3.7239E+01 | 5.4702E+01 | -5.3684E+01 | 3.3829E+01 |
| 6 | -3.4565 | 3.1521E-01 | -3.016E+00 | 9.6873E+00 | -1.9405E+01 | 2.5188E+01 | -2.1122E+01 | 1.104E+01 |
| 7 | -3.6373 | 4.6602E-01 | -1.5687E+00 | 3.5642E+00 | -6.1203E+00 | 6.9834E+00 | -5.0566E+00 | 2.2338E+00 |
| 8 | 3.9678 | 8.5666E-02 | -1.2274E+00 | 1.9859E+00 | -2.4342E+00 | 2.3379E+00 | -1.5072E+00 | 5.8754E-01 |
| 9 | -5.3775 | -9.6837E-02 | -2.2544E-01 | 4.1781E-01 | -3.6318E-01 | 1.8959E-01 | -6.1798E-02 | 1.2318E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.7366E+01 | -2.132E+01 |
| 3 | -1.2816E+05 | 8.4623E+04 |
| 4 | -7.2113E+05 | 5.7151E+05 |
| 5 | -1.2447E+01 | 2.0509E+00 |
| 6 | -3.2665E+00 | 4.169E-01 |
| 7 | -5.4892E-01 | 5.753E-02 |
| 8 | -1.2389E-01 | 1.0805E-02 |
| 9 | -1.3763E-03 | 6.6193E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.0 deg | 2.214 | mm | 0.0443 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Corrected on 2026-12-30: the stop is 0.198 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.676 leads there.
