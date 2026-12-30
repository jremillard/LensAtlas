# Camera lens, 6 elements, 11.54 mm, f/2.22

- lens: US11782237B2/table-1
- source: US11782237B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.54
- f_number: 2.22
- half_field_deg: 32.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 11.54 mm at f/2.22, with a half field of
32.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.362 behind surface 9, as printed in the patent. The patent counts it from the front of the
  first lens: 3.68 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.68 | air | printed place of the stop |
| 2 | 6.686 | 0.869 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -9.31 | 0.053 | air | 2 in the patent, asphere |
| 4 | 7.968 | 0.37 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 4.177 | 0.325 | air | 4 in the patent, asphere |
| 6 | -5.506 | 0.326 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -18.591 | 0.03 | air | 6 in the patent, asphere |
| 8 | 8.224 | 0.345 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 7.443 | 0.551 | air | 8 in the patent, asphere |
| 10 | 7.898 | 0.881 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -14.125 | 6.2 | air | 10 in the patent, asphere |
| 12 | -11.627 | 2.302 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 10.005 | 0.789 | air | 12 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3437 | -1.5536E-03 | -2.1814E-04 | -5.2204E-05 | 1.2918E-05 | -2.6322E-06 | 1.6917E-07 | 0 |
| 3 | -2.9453 | 6.321E-03 | -1.7179E-03 | 4.2092E-04 | -8.5913E-05 | 1.025E-05 | -7.0759E-07 | 2.3418E-08 |
| 4 | -53.541 | -7.0062E-03 | -1.6288E-03 | 5.7945E-04 | -6.2548E-05 | 4.5028E-08 | 5.3316E-07 | -3.086E-08 |
| 5 | -12.605 | -7.059E-03 | -4.0186E-04 | 2.4459E-04 | -4.8338E-05 | 1.1826E-05 | -1.6873E-06 | 8.3532E-08 |
| 6 | 0.30483 | 3.8612E-02 | -9.8656E-03 | 2.6323E-03 | -6.2004E-04 | 1.0376E-04 | -9.4894E-06 | 3.3123E-07 |
| 7 | -105 | 2.7458E-02 | -1.2052E-02 | 3.7483E-03 | -8.8959E-04 | 1.424E-04 | -1.292E-05 | 4.7713E-07 |
| 8 | -2.3143 | -1.086E-02 | 2.315E-03 | 7.7643E-04 | -3.2449E-04 | 5.7035E-05 | -5.6157E-06 | 2.269E-07 |
| 9 | 0.589 | -1.6647E-02 | 5.6862E-03 | -5.8196E-04 | 7.8285E-05 | -1.5366E-05 | 1.165E-06 | -3.3971E-08 |
| 10 | 6.4645 | -7.2346E-03 | 5.7069E-04 | 2.1933E-04 | -7.0607E-05 | 1.2945E-05 | -1.302E-06 | 3.5595E-08 |
| 11 | -6.7262 | 2.1573E-03 | -1.875E-04 | 3.3696E-04 | -1.1731E-04 | 2.961E-05 | -3.7316E-06 | 1.7736E-07 |
| 12 | 0.67997 | -4.1925E-03 | 3.3408E-04 | -3.5891E-05 | 2.7299E-06 | -1.1609E-07 | 2.7001E-09 | -2.699E-11 |
| 13 | -32.136 | -1.3375E-03 | 6.5269E-05 | -2.3302E-06 | 3.9282E-08 | -2.4623E-10 | -2.3444E-12 | 6.5758E-14 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | -4.1038E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.54 | mm | 0.0462 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.75 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Corrected on 2026-12-30: the stop is 1.362 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the fourth and the
  fifth lens, and the printed distance of 3.68 leads there. At half to two thirds of the field the
  light spot is now 40 micrometers (rms radius); before, it was 461.
