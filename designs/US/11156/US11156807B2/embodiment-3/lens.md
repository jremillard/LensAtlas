# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11156807B2/embodiment-3
- source: US11156807B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm at f/1.8, with a half field of
41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.312 | air | stop in the patent, stop |
| 2 | 1.681 | 0.306 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.025 | 0.153 | air | 2 in the patent, asphere |
| 4 | 1.794 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.564 | 0.06 | air | 4 in the patent, asphere |
| 6 | 2.31 | 0.572 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 139.37 | 0.359 | air | 6 in the patent, asphere |
| 8 | -93.919 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 5.392 | 0.196 | air | 8 in the patent, asphere |
| 10 | -18.047 | 1.159 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.892 | 0.219 | air | 10 in the patent, asphere |
| 12 | -9.074 | 0.459 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.009 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.282 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.8704 | -2.2447E-02 | 3.7862E-03 | -1.0288E-02 | 7.2315E-04 | 0 | 0 | 0 |
| 3 | -3.7633 | -1.645E-02 | 5.4548E-02 | -4.9789E-02 | 2.469E-02 | 0 | 0 | 0 |
| 4 | 0.3499 | -2.0174E-01 | 2.6844E-02 | 4.795E-03 | -4.8767E-03 | 0 | 0 | 0 |
| 5 | -1.9987 | -1.0575E-01 | -1.1155E-02 | 4.9651E-02 | -3.3431E-02 | 0 | 0 | 0 |
| 6 | 2.8556 | -4.7122E-02 | -9.1025E-03 | -8.8474E-02 | 1.0781E-01 | -8.4354E-02 | 0 | 0 |
| 7 | -90 | -4.9859E-02 | 5.7491E-04 | -1.0958E-02 | -8.9185E-02 | 1.8372E-01 | -1.7998E-01 | 6.2372E-02 |
| 8 | -90 | -3.1532E-01 | 2.8595E-01 | -6.4519E-01 | 7.7341E-01 | -4.3263E-01 | 9.375E-02 | 0 |
| 9 | -89.985 | -2.2838E-01 | 3.0647E-01 | -5.1054E-01 | 4.8641E-01 | -2.1217E-01 | 3.4019E-02 | 0 |
| 10 | -90 | -1.1294E-01 | 1.8426E-01 | -2.5061E-01 | 1.5017E-01 | -3.4054E-02 | 1.9258E-04 | 0 |
| 11 | -3.7918 | -1.3858E-01 | 1.4713E-01 | -1.4973E-01 | 1.0507E-01 | -4.8208E-02 | 1.2751E-02 | -1.3892E-03 |
| 12 | -74.017 | -7.5366E-03 | -3.6822E-02 | 1.9799E-02 | -4.1603E-03 | 4.1245E-04 | -1.6187E-05 | 0 |
| 13 | -5.8807 | -3.1484E-02 | 5.7127E-03 | -8.9549E-04 | 1.5138E-04 | -2.9713E-05 | 3.4283E-06 | -1.4707E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
