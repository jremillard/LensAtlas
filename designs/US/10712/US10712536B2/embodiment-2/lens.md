# Miniature camera lens, 6 elements, 4.136 mm, f/2.2

- lens: US10712536B2/embodiment-2
- source: US10712536B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.136
- f_number: 2.2
- half_field_deg: 43.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.136 mm at f/2.2, with a half field of
43.48 degrees.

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
- Half field: 43.485 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.985 | 0.471 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.935 | 0.034 | air | 2 in the patent, asphere |
| 4 | 3.471 | 0.215 | 1.9229 / 18.9 | 3 in the patent, element 2, asphere |
| 5 | 2.988 | 0.348 | air | 4 in the patent, asphere |
| 6 | -4.328 | 0.21 | 1.859 / 22.73 | 5 in the patent, element 3, asphere |
| 7 | -13.724 | 0.086 | air | 6 in the patent, asphere |
| 8 | 5.833 | 0.448 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -22.044 | 0.725 | air | 8 in the patent, asphere |
| 10 | 20.28 | 0.755 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.711 | 0.771 | air | 10 in the patent, asphere |
| 12 | -1.654 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.233 | 0.225 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3325 | 6.1786E-03 | 1.4806E-03 | -1.5866E-02 | 1.4609E-02 | 2.6154E-03 | -8.7296E-03 | 6.5658E-04 |
| 3 | -129.13 | -1.1244E-02 | -9.5129E-03 | 2.0387E-02 | 8.4548E-03 | -5.6433E-03 | -1.6173E-02 | 1.2614E-03 |
| 4 | -10.302 | -3.7323E-02 | -1.1619E-02 | 2.6308E-02 | 1.5086E-02 | -6.2048E-03 | -1.0265E-02 | -7.6181E-04 |
| 5 | -0.29416 | -4.9179E-02 | -3.0214E-02 | 1.4246E-02 | 1.4333E-02 | -1.3021E-03 | -7.9758E-03 | 5.1178E-03 |
| 6 | 13.375 | 2.8242E-03 | 1.865E-03 | -4.9538E-03 | 6.8489E-04 | -1.1235E-03 | 1.6999E-03 | 1.2792E-02 |
| 7 | 100.42 | -3.2864E-02 | 5.3683E-02 | 1.4091E-02 | -1.3872E-02 | -2.0241E-04 | -2.2223E-04 | 1.7241E-03 |
| 8 | -55.478 | -9.9273E-02 | 4.5629E-02 | 4.2962E-04 | -9.5219E-04 | -1.7541E-04 | -3.6066E-04 | -1.9681E-05 |
| 9 | 172.61 | -6.4268E-02 | -8.0098E-04 | -6.057E-03 | 4.1363E-03 | 1.0362E-04 | -1.0306E-04 | 2.2232E-04 |
| 10 | 29.751 | -3.5073E-02 | 1.1988E-02 | -3.2524E-03 | -5.0886E-05 | 6.6466E-05 | 1.9617E-05 | -3.4687E-06 |
| 11 | -0.62572 | 2.475E-02 | 5.7712E-03 | -6.4376E-04 | 2.4393E-04 | -3.5344E-05 | -6.1547E-06 | 1.114E-06 |
| 12 | -3.1433 | -2.4406E-02 | 5.9307E-03 | 1.504E-04 | -6.8051E-05 | -5.9336E-06 | 1.5365E-06 | -7.3955E-08 |
| 13 | 0.45848 | -3.4132E-02 | 3.2767E-03 | -1.6411E-04 | 8.787E-06 | -5.9689E-06 | 8.2829E-07 | -3.3622E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.136 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.485 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
