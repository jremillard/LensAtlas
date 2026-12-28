# Miniature camera lens, 6 elements, 3.791 mm, f/2.1

- lens: US11353684B2/embodiment-1
- source: US11353684B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.791
- f_number: 2.1
- half_field_deg: 38.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.791 mm at f/2.1, with a half field of
38.17 degrees.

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
- Half field: 38.175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 2.4209 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.7681 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.6542 | 0.62 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -12.7351 | 0.459 | air | 4 in the patent, asphere |
| 6 | 31.9978 | 0.253 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 7.0603 | 0.36 | air | 6 in the patent, asphere |
| 8 | -2.4306 | 0.783 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.4457 | 0.03 | air | 8 in the patent, asphere |
| 10 | 4.8108 | 0.61 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -8.8116 | 0.482 | air | 10 in the patent, asphere |
| 12 | -2.079 | 0.23 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 3.8465 | 0.159 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.0255 | -6.2596E-02 | 8.189E-03 | -3.8409E-02 | -8.9454E-02 | 2.5436E-01 | -2.4852E-01 | 9.0884E-02 |
| 3 | -10.956 | 1.6244E-03 | 2.9087E-02 | -2.7003E-01 | 3.9058E-01 | -3.3583E-01 | 1.5429E-01 | -2.2866E-02 |
| 4 | -9.8005 | 1.2131E-01 | 3.6869E-02 | -1.3279E-01 | 1.563E-01 | -6.8661E-02 | -3.1395E-03 | 8.7605E-03 |
| 5 | 3.8151 | -3.7396E-02 | 1.5911E-02 | 1.0218E-01 | -1.8623E-01 | 3.004E-01 | -2.6865E-01 | 8.4285E-02 |
| 6 | -86.384 | -2.2323E-01 | -1.1426E-02 | 7.3059E-02 | -1.7271E-02 | -1.6325E-03 | 2.6393E-02 | -3.511E-02 |
| 7 | -32.915 | -1.429E-01 | 3.9595E-03 | 2.1907E-02 | 9.2609E-03 | 4.7987E-03 | -3.7479E-03 | -8.9083E-04 |
| 8 | 2.938 | 7.6661E-02 | -6.2958E-02 | 5.5223E-03 | 1.4833E-03 | -3.0817E-03 | 8.1608E-04 | 5.6767E-03 |
| 9 | -2.6056 | -7.0316E-02 | 1.5849E-02 | -6.3686E-03 | -1.5734E-03 | -5.6951E-04 | 2.5996E-05 | 3.1745E-04 |
| 10 | 0.44619 | -6.7119E-02 | 1.3174E-02 | -4.1255E-03 | -6.4853E-04 | 2.6137E-04 | 8.7769E-05 | -2.7494E-05 |
| 11 | 20.188 | -1.4806E-02 | -1.2624E-02 | 7.8268E-04 | 3.1974E-04 | 3.3854E-05 | 6.9262E-06 | 2.0659E-06 |
| 12 | -7.6641 | -7.55E-02 | 5.2465E-03 | 1.2425E-03 | -3.9299E-05 | -1.4981E-05 | -1.6286E-06 | 1.3137E-06 |
| 13 | -13.332 | -5.0876E-02 | 1.2686E-02 | -1.7111E-03 | 2.6354E-05 | 8.5337E-06 | 5.2196E-07 | -1.2338E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.791 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.175 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
