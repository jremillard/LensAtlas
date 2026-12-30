# Miniature camera lens, 3 elements, 1.788 mm, f/2.45

- lens: US11644644B2/table-5
- source: US11644644B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.788
- f_number: 2.45
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.788 mm at f/2.45, with a half field of
44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.051 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.368 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.368 | air | printed place of the stop |
| 2 | 2.708 | 0.317 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -6.617 | 0.624 | air | 2 in the patent, asphere |
| 4 | -1.35 | 0.524 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -0.567 | 0.053 | air | 4 in the patent, asphere |
| 6 | 0.772 | 0.243 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 0.446 | 0.619 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.238 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 9.4709 | -7.6398E-01 | 1.92E+01 | -3.3552E+02 | 3.285E+03 | -1.9301E+04 | 6.9522E+04 | -1.5039E+05 |
| 3 | 104.54 | -1.0618E+00 | 3.1596E+01 | -6.1622E+02 | 8.0532E+03 | -7.0927E+04 | 4.1119E+05 | -1.4903E+06 |
| 4 | -2.5891 | -2.2837E-01 | 2.65E+00 | -6.2196E+01 | 5.5868E+02 | -2.935E+03 | 9.4206E+03 | -1.7658E+04 |
| 5 | -2.3986 | 8.3305E-02 | -1.0635E+01 | 1.0518E+02 | -6.5744E+02 | 2.6216E+03 | -6.591E+03 | 1.0018E+04 |
| 6 | -1.7966 | -1.0893E+00 | 1.3726E+00 | -1.0815E+00 | 7.5051E-01 | -7.6432E-01 | 7.7307E-01 | -4.7805E-01 |
| 7 | -2.8566 | -6.6552E-01 | 1.0697E+00 | -1.3531E+00 | 1.3425E+00 | -1.0086E+00 | 5.3208E-01 | -1.811E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.793E+05 | -9.0506E+04 |
| 3 | 3.0381E+06 | -2.645E+06 |
| 4 | 1.7635E+04 | -7.2288E+03 |
| 5 | -8.3289E+03 | 2.8955E+03 |
| 6 | 1.534E-01 | -1.9805E-02 |
| 7 | 3.5447E-02 | -3.0329E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.788 | mm | 0.00715 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.0 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.051 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.368 leads there. At half to two thirds of the field the
  light spot is now 2.8 micrometers (rms radius); before, it was 6.
