# Miniature camera lens, 6 elements, 3.258 mm, f/2.4

- lens: US12210140B2/embodiment-2
- source: US12210140B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.258
- f_number: 2.4
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.258 mm at f/2.4, with a half field of
39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.372 | 0.456 | 1.5393 / 52.29 | 1 in the patent, element 1, asphere |
| 3 | -14.163 | 0.283 | air | 2 in the patent, asphere |
| 4 | 5.45 | 0.3 | 1.6586 / 20.35 | 3 in the patent, element 2, asphere |
| 5 | 2.372 | 0.187 | air | 4 in the patent, asphere |
| 6 | 5.922 | 0.649 | 1.5417 / 50.35 | 5 in the patent, element 3, asphere |
| 7 | -4.819 | 0.215 | air | 6 in the patent, asphere |
| 8 | -1.216 | 0.3 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -1.94 | 0.068 | air | 8 in the patent, asphere |
| 10 | 2.765 | 0.537 | 1.5517 / 44.39 | 9 in the patent, element 5, asphere |
| 11 | -14.218 | 0.023 | air | 10 in the patent, asphere |
| 12 | 0.922 | 0.403 | 1.557 / 40.97 | 11 in the patent, element 6, asphere |
| 13 | 0.623 | 0.329 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5163 / 64.14 | 13 in the patent |
| 15 | infinity | 0.64 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1417 | -5.1147E-02 | 2.3486E-01 | -3.5579E+00 | 2.5377E+01 | -1.1389E+02 | 3.2244E+02 | -5.6256E+02 |
| 3 | -11.27 | -1.362E-01 | 3.0859E-01 | -4.1559E+00 | 2.8638E+01 | -1.199E+02 | 3.0708E+02 | -4.7012E+02 |
| 4 | 2.7413 | -2.0861E-01 | 1.7726E-01 | -4.6157E-01 | 9.3103E-01 | -6.1081E-01 | -6.1914E-01 | 1.0245E+00 |
| 5 | -0.051601 | -2.2633E-01 | 3.5796E-01 | -1.4319E+00 | 4.8014E+00 | -1.1723E+01 | 1.9382E+01 | -2.0275E+01 |
| 6 | 0.35912 | -1.4164E-01 | 2.6909E-01 | -1.2409E+00 | 4.0944E+00 | -9.895E+00 | 1.5836E+01 | -1.5949E+01 |
| 7 | 3.9691 | -3.0203E-01 | 7.0202E-01 | -1.5162E+00 | 1.9452E+00 | -1.3806E+00 | 3.2573E-01 | 1.1191E-01 |
| 8 | -0.01264 | -4.0189E-01 | 2.4245E+00 | -6.4403E+00 | 1.1003E+01 | -1.2496E+01 | 9.2838E+00 | -4.2637E+00 |
| 9 | -0.22006 | -5.227E-01 | 1.9351E+00 | -4.6124E+00 | 7.5919E+00 | -8.5906E+00 | 6.4881E+00 | -3.0971E+00 |
| 10 | -8.6863 | 1.7615E-01 | -4.4268E-01 | 4.6124E-01 | -2.3643E-01 | -1.4139E-02 | 7.0248E-02 | -3.1117E-02 |
| 11 | 11.493 | 4.8558E-01 | -1.1567E+00 | 1.5108E+00 | -1.2403E+00 | 6.5019E-01 | -2.186E-01 | 4.5683E-02 |
| 12 | -4.3262 | -3.3506E-01 | -3.9414E-02 | 2.4246E-01 | -1.6651E-01 | 5.5013E-02 | -9.7138E-03 | 8.5495E-04 |
| 13 | -3.3306 | -2.726E-01 | 2.02E-01 | -1.0038E-01 | 3.1325E-02 | -5.0773E-03 | 1.7469E-05 | 1.4058E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.5223E+02 | -2.3314E+02 |
| 3 | 3.9437E+02 | -1.3913E+02 |
| 4 | 4.7436E-02 | -3.8013E-01 |
| 5 | 1.2067E+01 | -3.0733E+00 |
| 6 | 9.1718E+00 | -2.263E+00 |
| 7 | -2.2048E-02 | -1.6806E-02 |
| 8 | 1.0809E+00 | -1.0902E-01 |
| 9 | 8.4186E-01 | -9.8933E-02 |
| 10 | 5.7946E-03 | -4.1596E-04 |
| 11 | -5.3974E-03 | 2.7565E-04 |
| 12 | -2.3749E-05 | -7.9619E-07 |
| 13 | -2.1685E-05 | 1.0833E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.258 | mm | 0.013 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.804 | mm | 0.0304 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.633 | mm | 0.0531 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.011 | mm | 0.0401 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.828 | mm | 0.0466 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.244 | mm | 0.034 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.661 | mm | 0.0533 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 2.671 | mm | 0.0534 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
