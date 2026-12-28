# Miniature camera lens, 6 elements, 3.803 mm, f/2.1

- lens: US10641990B2/embodiment-1
- source: US10641990B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.803
- f_number: 2.1
- half_field_deg: 38.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.803 mm at f/2.1, with a half field of
38.21 degrees.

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
- Half field: 38.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.374 | 0.24 | 1.7174 / 29.5 | 1 in the patent, element 1, asphere |
| 3 | 1.764 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.764 | 0.617 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -8.915 | 0.631 | air | 4 in the patent, asphere |
| 6 | -6.204 | 0.495 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 11.126 | 0.21 | air | 6 in the patent, asphere |
| 8 | -2.482 | 0.471 | 1.713 / 53.94 | 7 in the patent, element 4, asphere |
| 9 | -1.69 | 0.035 | air | 8 in the patent, asphere |
| 10 | 4.119 | 0.617 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -6.584 | 0.656 | air | 10 in the patent, asphere |
| 12 | -1.82 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 5.862 | 0.181 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.864 | -3.1456E-04 | -3.2733E-02 | -3.5064E-02 | 4.0885E-02 | 2.9175E-02 | -8.5169E-02 | 4.4946E-02 |
| 3 | -4.491 | 1.0266E-02 | -2.9238E-02 | -7.2329E-02 | 1.0232E-01 | -4.0799E-02 | -2.4502E-02 | 2.2251E-02 |
| 4 | -3.0578 | 5.5029E-02 | 5.6063E-03 | -3.2038E-02 | 3.652E-02 | -6.2861E-03 | -4.1815E-03 | -2.8266E-04 |
| 5 | 0 | -3.4241E-02 | 4.0744E-03 | 2.9171E-02 | -3.5686E-02 | 3.4827E-02 | -1.9472E-02 | 1.1754E-03 |
| 6 | 0 | -1.753E-01 | 1.2686E-02 | 4.1271E-02 | -7.6812E-02 | 1.1735E-02 | 6.7236E-02 | -4.5026E-02 |
| 7 | 0 | -1.3424E-01 | 4.6913E-02 | -1.2034E-02 | 3.9571E-03 | 2.5495E-03 | -1.4893E-03 | 3.1462E-04 |
| 8 | 1.7865 | 4.4973E-02 | -1.5157E-02 | 1.7987E-02 | 1.5622E-03 | -1.6615E-03 | -1.8034E-04 | 3.4612E-04 |
| 9 | -3.0655 | -4.7587E-02 | 9.2549E-03 | 6.1893E-03 | -1.1168E-03 | -1.0528E-04 | 2.7232E-04 | -4.3302E-05 |
| 10 | 0 | -2.8752E-02 | 1.785E-03 | 4.6768E-04 | -2.1386E-04 | -3.3098E-05 | 5.2638E-06 | -7.9729E-07 |
| 11 | 0 | 3.8606E-03 | 2.1119E-03 | 4.3123E-04 | -1.1727E-04 | -4.2402E-05 | -1.699E-06 | 1.5773E-06 |
| 12 | -3.6303 | -3.1006E-02 | 5.4084E-03 | 6.5373E-04 | -7.2754E-05 | -1.1012E-05 | -1.1925E-06 | 4.809E-07 |
| 13 | 1.4584 | -2.583E-02 | 1.8743E-03 | 2.3392E-05 | -1.6253E-05 | -2.8903E-06 | 1.816E-08 | 4.2975E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.803 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.21 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
