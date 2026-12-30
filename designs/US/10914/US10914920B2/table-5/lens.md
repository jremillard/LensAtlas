# Miniature camera lens, 7 elements, 4.159 mm, f/1.78

- lens: US10914920B2/table-5
- source: US10914920B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.159
- f_number: 1.78
- half_field_deg: 39.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.159 mm at f/1.78, with a half field
of 39.55 degrees.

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
- Half field: 39.545 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.232 | air | stop in the patent, stop |
| 2 | 2.051 | 0.648 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 12.467 | 0.039 | air | 2 in the patent, asphere |
| 4 | 3.646 | 0.273 | 1.658 / 21.49 | 3 in the patent, element 2, asphere |
| 5 | 2.481 | 0.55 | air | 4 in the patent, asphere |
| 6 | -5.954 | 0.341 | 1.727 / 21.5 | 5 in the patent, element 3, asphere |
| 7 | -7.6 | 0.046 | air | 6 in the patent, asphere |
| 8 | 16.399 | 0.524 | 1.5462 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | 16.3 | 0.288 | air | 8 in the patent, asphere |
| 10 | -67.973 | 0.535 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -1.331 | 0.072 | air | 10 in the patent, asphere |
| 12 | -10.21 | 0.418 | 1.6417 / 23.97 | 11 in the patent, element 6, asphere |
| 13 | 49.431 | 0.288 | air | 12 in the patent, asphere |
| 14 | -8.01382268 | 0.425 | 1.5462 / 55.95 | 13 in the patent, element 7, asphere |
| 15 | 2.013930329 | 0.5 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5187 / 64.17 | 15 in the patent |
| 17 | infinity | 0.419 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24616 | 8.7134E-03 | -3.4228E-04 | 4.0745E-04 | 1.0503E-03 | 4.4668E-05 | -6.7134E-04 | 1.2377E-04 |
| 3 | -99.009 | -2.1242E-02 | 7.6518E-03 | 3.5581E-03 | -7.7349E-04 | -2.4153E-03 | -7.5647E-04 | 7.534E-04 |
| 4 | -13.799 | -2.6252E-02 | -4.7358E-03 | 8.9054E-03 | -1.9476E-03 | 1.56E-04 | -2.4088E-04 | -3.3015E-04 |
| 5 | -4.3775 | -3.1328E-03 | -1.5017E-02 | 1.6588E-03 | -4.1349E-04 | -1.1769E-03 | -2.3299E-03 | 2.5364E-03 |
| 6 | 14.506 | -3.7436E-02 | -3.7589E-02 | -3.1936E-02 | 7.8982E-03 | 1.1386E-02 | -5.2191E-03 | 7.1518E-03 |
| 7 | 24.457 | -1.8072E-02 | -3.9807E-02 | 5.5249E-03 | 7.2072E-03 | 1.1717E-04 | -1.2119E-03 | 1.5339E-03 |
| 8 | 91.144 | -4.7604E-02 | 1.6164E-02 | 2.2585E-03 | -6.6153E-04 | -5.2126E-04 | -1.8412E-04 | 2.6209E-05 |
| 9 | -18.622 | -7.3328E-02 | 3.1761E-03 | 2.1309E-03 | -4.1243E-04 | -2.3675E-04 | 7.3486E-06 | -2.7317E-05 |
| 10 | 99.002 | -4.344E-02 | -1.9856E-03 | -5.5801E-04 | -1.17E-03 | 1.4901E-04 | 9.2817E-05 | 1.3514E-06 |
| 11 | -3.3657 | -3.2812E-02 | 1.8657E-02 | -7.8995E-04 | -3.8682E-04 | -2.1754E-05 | 9.2905E-06 | -2.2958E-06 |
| 12 | -44.274 | -1.2014E-02 | 1.3965E-04 | 3.5312E-04 | -3.0603E-06 | -3.5309E-05 | 3.387E-08 | 1.0788E-06 |
| 13 | 74.279 | -8.8375E-03 | 1.4984E-04 | 7.9187E-05 | 8.3979E-06 | -6.7669E-07 | -1.1314E-07 | 1.8657E-08 |
| 14 | 2.0426 | -4.2208E-03 | 2.2636E-03 | 3.5179E-05 | -1.4531E-05 | -1.1847E-06 | -1.6576E-08 | 1.2327E-08 |
| 15 | -8.97 | -2.4422E-02 | 4.3317E-03 | -5.1049E-04 | 2.0447E-05 | 1.1349E-06 | 1.7312E-08 | -1.1326E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.159 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.397 | mm | 0.0352 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.017 | mm | 0.104 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.414 | mm | 0.331 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5703.607 | mm | 45.6 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.478 | mm | 0.0198 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.151 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.903 | mm | 0.0232 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Index: the patent says that the index is at the d line, but 3 of the 5 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5187 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
