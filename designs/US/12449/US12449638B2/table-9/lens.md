# Miniature camera lens, 6 elements, 6.696 mm, f/2.05

- lens: US12449638B2/table-9
- source: US12449638B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.696
- f_number: 2.05
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.696 mm at f/2.05, with a half field
of 24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.847 | air | stop in the patent, stop |
| 2 | 1.816 | 1.204 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -3.352 | 0.087 | air | 2 in the patent, asphere |
| 4 | -7.247 | 0.208 | 1.6701 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.81 | 0.197 | air | 4 in the patent, asphere |
| 6 | -24.487 | 0.278 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 4.897 | 0.504 | air | 6 in the patent, asphere |
| 8 | 14.44 | 0.163 | 1.5876 / 29.04 | 7 in the patent, element 4, asphere |
| 9 | 6.287 | 1.24 | air | 8 in the patent, asphere |
| 10 | -39.557 | 1.025 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | -5.82 | 0.076 | air | 10 in the patent, asphere |
| 12 | -4.085 | 0.223 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 55.893 | 0.461 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.414 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.34377 | 3.515E-03 | 2.3512E-03 | -3.0363E-03 | 1.7039E-03 | -4.6907E-04 | -7.263E-05 | 3.3102E-05 |
| 3 | -75.715 | 6.6227E-02 | -9.9797E-02 | 1.0697E-01 | -7.2086E-02 | 2.882E-02 | -6.1818E-03 | 5.4874E-04 |
| 4 | -593.98 | 1.8328E-01 | -3.5905E-01 | 5.877E-01 | -5.5841E-01 | 3.0569E-01 | -8.7563E-02 | 1.0057E-02 |
| 5 | 13.281 | 9.9351E-02 | -2.9679E-01 | 8.3235E-01 | -1.0152E+00 | 6.6183E-01 | -2.1053E-01 | 2.6974E-02 |
| 6 | -3300 | 8.4955E-02 | 7.178E-02 | -1.4626E-02 | -8.4972E-02 | 1.3101E-01 | -9.0856E-02 | 2.9296E-02 |
| 7 | 14.537 | 9.8844E-02 | 1.7268E-02 | -1.6598E-01 | 2.6645E-01 | -3.3004E-01 | 2.3558E-01 | -7.7409E-02 |
| 8 | -44.842 | -2.1255E-01 | -7.8127E-03 | 1.8965E-01 | -6.2276E-01 | 8.6849E-01 | -6.1815E-01 | 1.6171E-01 |
| 9 | -50.6 | -1.6906E-01 | 7.0073E-02 | -1.1137E-01 | 1.7436E-01 | -1.6168E-01 | 7.446E-02 | -9.5779E-03 |
| 10 | 396.97 | -4.5945E-02 | 8.4439E-02 | -1.3976E-01 | 1.0303E-01 | -3.9919E-02 | 7.7646E-03 | -5.9064E-04 |
| 11 | -122.01 | -1.0305E-01 | 7.4054E-02 | -4.3817E-02 | 1.4673E-02 | -2.6477E-03 | 2.1593E-04 | -4.3677E-06 |
| 12 | -77.208 | -2.0794E-01 | 1.6674E-01 | -6.786E-02 | 1.616E-02 | -2.2725E-03 | 1.7484E-04 | -5.6558E-06 |
| 13 | 371.32 | -1.1144E-01 | 8.5504E-02 | -3.4373E-02 | 8.0296E-03 | -1.1091E-03 | 8.3219E-05 | -2.5867E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.696 | mm | 0.0268 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.245 | mm | 0.034 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.448 | mm | 0.0596 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.972 | mm | 0.152 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.111 | mm | 0.0809 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.088 | mm | 0.0567 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.2 deg | 3.1 | mm | 0.062 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.28478): same 550 nm focal lengths, -4.285 vs
  -4.245.
- **Doubtful value** `f_element5` (calculated 10.2004): same, 10.200 vs 10.111.
