# Miniature camera lens, 5 elements, 5.59 mm

- lens: US10996438B2/embodiment-1
- source: US10996438B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.59
- f_number: not given
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.59 mm, with a half field of 22.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4461 | air | stop in the patent, stop |
| 2 | 1.4329 | 0.6889 | 1.546 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | -14.3853 | 0.0689 | air | 2 in the patent, asphere |
| 4 | -44.8622 | 0.2 | 1.666 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 3.7236 | 0.9078 | air | 4 in the patent, asphere |
| 6 | -8.8827 | 0.2 | 1.546 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | 6.929 | 0.7513 | air | 6 in the patent, asphere |
| 8 | -20.8201 | 0.4016 | 1.666 / 20.41 | 7 in the patent, element 4, asphere |
| 9 | -4.5035 | 0.4246 | air | 8 in the patent, asphere |
| 10 | -2.0922 | 0.4223 | 1.546 / 56.11 | 9 in the patent, element 5, asphere |
| 11 | -93.4964 | 0.0423 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 | 11 in the patent |
| 13 | infinity | 0.6237 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.909 | 3.56E-02 | 2.6012E-03 | 4.65E-02 | -1.624E-01 | 3.409E-01 | 4.085E-01 | 2.583E-01 |
| 3 | -26.0563 | 7.5536E-03 | -8.91E-02 | 4.444E-01 | -1.2267E+00 | 1.956E+00 | 4.8087E+00 | 9.042E-01 |
| 4 | -96.8496 | -1.666E-04 | -1.451E-01 | 8.67E-01 | -2.6942E+00 | 4.876E+00 | -5.0892E+00 | 2.8505E+00 |
| 5 | 0.9038 | 1.07E-02 | -1.038E-01 | 7.179E-01 | -2.505E+00 | 5.1778E+00 | -6.1968E+00 | 3.991E+00 |
| 6 | 89.3317 | -3.45E-02 | -2.842E-01 | 1.7139E+00 | -6.8422E+00 | 1.6812E+01 | -2.5282E+01 | 2.1028E+01 |
| 7 | 36.9521 | -3.689E-03 | -2.34E-02 | 8.87E-02 | 9.09E-02 | -5.998E-01 | 9.108E-01 | -6.044E-01 |
| 8 | 99 | -8.903E-03 | -1.864E-01 | 3.806E-01 | -5.786E-01 | 5.624E-01 | -3.181E-01 | 9.65E-02 |
| 9 | 3.28 | 4.1E-02 | -2.238E-01 | 4.005E-01 | 4.9E-01 | 3.767E-01 | 4.703E-01 | 4.14E-02 |
| 10 | -0.1227 | -4.37E-02 | 8.15E-02 | -1.04E-02 | -3.95E-02 | 3.75E-02 | 4.55E-02 | 3.1998E-03 |
| 11 | 99 | -1.884E-01 | 2.132E-01 | -1.717E-01 | 9.24E-02 | -3.2E-02 | 6.5775E-03 | -6.77E-04 |

| surface | A18 |
|---|---|
| 2 | -6.82E-02 |
| 3 | 4.914E-01 |
| 4 | -6.649E-01 |
| 5 | 4.0784E+00 |
| 6 | -7.4561E+04 |
| 7 | 1.429E-01 |
| 8 | 4.22E-02 |
| 9 | 4.195E-03 |
| 10 | -2.671E-04 |
| 11 | 2.2985E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.59 | mm | 0.0224 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.15 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.1 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.54 | mm | 0.0683 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 12.8 degrees miss surface 10. Table 2 seems to have several
  misprints: many numbers begin with 4 where the signs of the row ask for a negative number (A14
  of surfaces 2, 3, 9 and 10, A18 of surfaces 3, 5 and 8), and A18 of surface 6 is printed
  -74561E+00, without a decimal point. The true numbers are not known. The numbers were compared
  with the text and stay as printed.
