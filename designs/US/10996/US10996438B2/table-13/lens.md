# Miniature camera lens, 5 elements, 5.29 mm

- lens: US10996438B2/table-13
- source: US10996438B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.29
- f_number: not given
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.29 mm, with a half field of 23.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5395 | 0.9138 | 1.546 / 56.11 | element 1, asphere |
| 2 | -4.0592 | 0.0748 | air | asphere |
| 3 | -11.0061 | 0.235 | 1.666 / 20.41 | element 2, asphere |
| 4 | 3.1052 | 0.1281 | air | asphere |
| 5 | infinity | 0.7943 | air | stop in the patent, stop |
| 6 | -28.1509 | 0.235 | 1.546 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | 4.3482 | 0.49 | air | 6 in the patent, asphere |
| 8 | -5.7766 | 0.5778 | 1.666 / 20.41 | 7 in the patent, element 4, asphere |
| 9 | -3.0779 | 0.2748 | air | 8 in the patent, asphere |
| 10 | -2.8381 | 0.3803 | 1.546 / 56.11 | 9 in the patent, element 5, asphere |
| 11 | -32.7559 | 0.3677 | air | 10 in the patent, asphere |
| 12 | infinity | 0.2106 | 1.517 / 64.17 | 11 in the patent |
| 13 | infinity | 0.2677 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5579 | 1.5324E-02 | -6.1635E-03 | 3.5694E-02 | -8.875E-02 | 1.3528E-01 | -1.3032E-01 | 7.661E-02 |
| 2 | -59.8754 | 3.97E-03 | -2.8207E-02 | 1.5623E-01 | -3.6247E-01 | 4.7349E-01 | -3.849E-01 | 1.9328E-01 |
| 3 | 21.4878 | -5.7449E-03 | -1.0044E-01 | 5.2359E-01 | -9.2786E-01 | 3.1155E-01 | 1.5597E+00 | -2.7985E+00 |
| 4 | -20.7191 | -5.7335E-02 | 1.3575E-01 | -1.0082E+00 | 6.6445E+00 | -2.4436E+01 | 5.2291E+01 | -6.5128E+01 |
| 6 | -99 | -4.5665E-01 | -4.8836E-01 | 7.8199E+00 | -5.297E+01 | 2.2376E+02 | -5.9253E+02 | 9.5621E+02 |
| 7 | -88.9915 | -2.9206E-01 | -5.2057E-02 | 1.3304E+00 | -5.2741E+00 | 1.5098E+01 | -2.7298E+01 | 2.9851E+01 |
| 8 | 15.0833 | -1.1606E-01 | 1.9581E-01 | -1.5513E+00 | 4.9322E+00 | -9.7733E+00 | 1.2608E+01 | -1.0189E+01 |
| 9 | -10.5228 | -1.263E-01 | 3.8321E-01 | -1.2964E+00 | 2.2242E+00 | -2.2816E+00 | 1.4679E+00 | -5.9148E-01 |
| 10 | -10.5384 | -2.8286E-01 | 9.3346E-01 | -2.2525E+00 | 3.2091E+00 | -2.7697E+00 | 1.4671E+00 | 4.6549E-01 |
| 11 | 99 | -2.1864E-01 | 4.4156E-01 | -7.7441E-01 | 8.5727E-01 | -5.9758E-01 | 2.6332E-01 | -7.1573E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.5634E-02 | 3.6612E-03 |
| 2 | -5.5263E-02 | 6.9572E-03 |
| 3 | 1.9755E+00 | -5.2873E-01 |
| 4 | 4.3706E+01 | -1.2172E+01 |
| 6 | -8.58E+02 | 3.2725E+02 |
| 7 | -1.7792E+01 | 4.3207E+00 |
| 8 | 4.7051E+00 | -9.4788E-01 |
| 9 | 1.4079E-01 | -1.5512E-02 |
| 10 | 8.122E-02 | -6.0015E-03 |
| 11 | 1.0988E-02 | -7.2909E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.29 | mm | 0.0212 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.88 | mm | 0.055 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.11 | mm | 0.0729 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.9 deg | 2.37 | mm | 0.0474 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, focal lengths of the elements.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 14.3 degrees miss surface 10. A16 of surface 10 (4.6549E-01)
  probably has the wrong sign: with a minus the light gets through almost to the edge and the
  image is sharp. The numbers were compared with the text and stay as printed.
