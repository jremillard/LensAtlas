# Miniature camera lens, 6 elements, 3.86 mm, f/2.4

- lens: US9235027B2/embodiment-6
- source: US9235027B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.4
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.86 mm at f/2.4, with a
half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.786 | 0.499 | 1.56 / 57 | element 1, asphere |
| 2 | 21.216 | 0.009 | air | asphere |
| 3 | infinity | 0.09 | air | stop |
| 4 | 2.719 | 0.28 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.569 | 0.502 | air | asphere |
| 6 | 12.304 | 0.401 | 1.56 / 57 | element 3, asphere |
| 7 | -4.308 | 0.314 | air | asphere |
| 8 | -0.842 | 0.327 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.23 | 0.05 | air | asphere |
| 10 | 1.492 | 0.51 | 1.56 / 57 | element 5, asphere |
| 11 | 3.595 | 0.603 | air | asphere |
| 12 | -2.324 | 0.27 | 1.535 / 55.7 | element 6, asphere |
| 13 | -46.512 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.44463 | -8.522E-03 | 1.3833E-02 | -6.093E-02 | 3.168E-02 | -1.4446E-02 | 8.9264E-03 | -2.0306E-02 |
| 2 | 3 | -1.1749E-01 | 2.2125E-01 | -3.6011E-01 | 2.6815E-01 | -6.7746E-02 | -1.8497E-02 | -3.2149E-02 |
| 4 | -21.932 | -6.7382E-02 | 2.1399E-01 | -2.5385E-01 | 1.5051E-01 | -3.1339E-02 | 1.1359E-02 | -3.2557E-02 |
| 5 | -2.8741 | -3.8831E-02 | 1.7208E-01 | -6.5711E-02 | -4.2613E-02 | 2.3429E-02 | 8.1485E-03 | 1.1659E-02 |
| 6 | -1 | -8.9937E-02 | 9.1695E-03 | -9.3073E-02 | 9.5551E-02 | -5.208E-02 | 4.8054E-02 | -1.5481E-02 |
| 7 | 7.9947 | -5.6506E-02 | 6.2745E-02 | -2.0823E-01 | 3.1716E-01 | -3.2139E-01 | 1.9622E-01 | -4.6517E-02 |
| 8 | -3.4629 | 1.0068E-02 | 3.1911E-02 | 9.783E-03 | -6.1362E-03 | 5.0711E-05 | -3.8271E-04 | 6.3394E-05 |
| 9 | -0.94138 | 9.311E-02 | -1.3558E-02 | 2.5804E-02 | -6.2181E-03 | -5.2191E-04 | 5.5247E-05 | 0 |
| 10 | -10.54 | 4.5391E-02 | -1.7218E-01 | 1.5202E-01 | -8.1977E-02 | 2.4866E-02 | -3.7251E-03 | 2.1166E-04 |
| 11 | -10 | 3.9906E-02 | -1.4285E-01 | 1.0778E-01 | -4.693E-02 | 1.2467E-02 | -1.8654E-03 | 1.1884E-04 |
| 12 | 0.042855 | 1.7763E-03 | -7.8263E-02 | 7.6942E-02 | -2.822E-02 | 5.2179E-03 | -4.7957E-04 | 1.7329E-05 |
| 13 | -1 | -6.8571E-02 | -1.4854E-02 | 3.1813E-02 | -1.4826E-02 | 3.2606E-03 | -3.4298E-04 | 1.3653E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.48 | mm | 0.0518 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.75 | mm | 0.046 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.15 | mm | 0.0492 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.19 | mm | 0.0335 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.58 | mm | 0.0366 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
