# Miniature camera lens, 6 elements, 3.397 mm, f/2.1

- lens: US10871633B2/embodiment-2
- source: US10871633B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.397
- f_number: 2.1
- half_field_deg: 41.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.397 mm at f/2.1, with a half field of
41.04 degrees.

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
- Half field: 41.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.437 | 0.21 | 1.651 / 21.523 | 1 in the patent, element 1, asphere |
| 3 | 1.166 | 0.11 | air | 2 in the patent, asphere |
| 4 | 2.097 | 0.34 | 1.804 / 46.57 | 3 in the patent, element 2, asphere |
| 5 | 4.308 | 0.11 | air | 4 in the patent, asphere |
| 6 | 2.612 | 0.388 | 1.553 / 71.685 | 5 in the patent, element 3, asphere |
| 7 | 17.61 | 0.362 | air | 6 in the patent, asphere |
| 8 | -5.085 | 0.476 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.324 | 0.292 | air | 8 in the patent, asphere |
| 10 | -0.743 | 0.302 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.096 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.613 | 0.921 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.556 | 0.797 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1435 | -1.2788E-01 | 1.0397E-01 | -2.0761E-01 | -3.633E-02 | 1.7716E-01 | 1.5571E-01 | -2.0944E-01 |
| 3 | -2.0619 | -1.0892E-01 | 2.409E-01 | -1.843E-01 | -3.7397E-01 | 1.8742E-01 | 6.4087E-01 | -5.3196E-01 |
| 4 | 2.7546 | -1.3157E-01 | 2.2027E-01 | -9.5046E-02 | -1.1535E-01 | -6.0617E-02 | -2.8451E-02 | 5.1145E-02 |
| 5 | -115.11 | 2.7149E-03 | -1.2564E-02 | 1.3891E-01 | 2.9834E-02 | -2.8955E-01 | -2.6618E-01 | 3.6067E-01 |
| 6 | 0.68957 | -1.5365E-01 | 1.8197E-01 | -1.2433E-01 | -3.1487E-02 | -3.2899E-02 | -1.2279E-02 | -9.8805E-02 |
| 7 | 76.906 | -9.1314E-02 | -4.914E-02 | -3.4212E-02 | -1.3905E-02 | -3.7397E-02 | -5.2245E-03 | -1.8556E-02 |
| 8 | 26.494 | -1.4705E-01 | -7.2369E-02 | -4.0635E-02 | -4.1387E-02 | 4.1374E-02 | 6.7307E-02 | -1.2122E-02 |
| 9 | 2.3162 | -6.7045E-02 | 5.2475E-03 | -2.7077E-03 | 1.8005E-03 | 3.4748E-02 | 2.6933E-02 | -3.254E-02 |
| 10 | -3.466 | -5.0792E-02 | -5.1151E-03 | -7.2039E-03 | 1.4971E-02 | 7.584E-03 | -5.4778E-03 | -5.1975E-03 |
| 11 | -3.3032 | -7.875E-03 | -1.1246E-02 | 5.5736E-03 | 1.3493E-03 | 4.3419E-04 | 5.1179E-04 | -1.0318E-04 |
| 12 | -11.08 | -1.1542E-01 | 1.6151E-02 | 1.1607E-03 | 8.7626E-05 | -2.3159E-05 | -1.8801E-05 | 2.3268E-06 |
| 13 | -4.8187 | -5.8614E-02 | 1.3951E-02 | -2.3871E-03 | 1.6318E-04 | 2.09E-06 | -7.4281E-07 | -1.4942E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.397 | mm | 0.0136 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.04 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
