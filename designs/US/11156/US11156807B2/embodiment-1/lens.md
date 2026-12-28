# Miniature camera lens, 6 elements, 3.488 mm, f/1.8

- lens: US11156807B2/embodiment-1
- source: US11156807B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.488
- f_number: 1.8
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.488 mm at f/1.8, with a half field of
41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.276 | air | stop in the patent, stop |
| 2 | 1.944 | 0.423 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.574 | 0.06 | air | 2 in the patent, asphere |
| 4 | 2.075 | 0.371 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.921 | 0.327 | air | 4 in the patent, asphere |
| 6 | 10.838 | 0.563 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 20.469 | 0.11 | air | 6 in the patent, asphere |
| 8 | 3.294 | 0.285 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.11 | 0.127 | air | 8 in the patent, asphere |
| 10 | 8.802 | 0.939 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.193 | 0.496 | air | 10 in the patent, asphere |
| 12 | -8.46 | 0.462 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.444 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.073 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0923 | -6.2098E-03 | -9.4218E-03 | 4.9921E-02 | -6.4138E-02 | 3.717E-02 | 0 | 0 |
| 3 | -60.255 | -1.2909E-01 | 3.0598E-01 | -3.5028E-01 | 2.4565E-01 | -7.241E-02 | 0 | 0 |
| 4 | 1.1236 | -3.2925E-01 | 3.9438E-01 | -3.6537E-01 | 1.1058E-01 | 8.917E-02 | -7.892E-02 | 0 |
| 5 | 0.0072834 | -9.1434E-02 | 1.3055E-02 | 1.155E-01 | -2.1666E-01 | 1.6837E-01 | -5.7493E-02 | 0 |
| 6 | 82.963 | -2.7929E-02 | -4.5716E-02 | 1.6788E-03 | 1.1311E-02 | -3.6604E-02 | 0 | 0 |
| 7 | -89.993 | -2.2034E-01 | 2.7492E-01 | -3.4691E-01 | 6.7841E-02 | 1.8345E-01 | -1.651E-01 | 4.5772E-02 |
| 8 | 4.3939 | -5.1487E-01 | 5.6503E-01 | -5.771E-01 | 2.4645E-01 | 1.3777E-02 | -2.2592E-02 | 0 |
| 9 | -12.346 | -2.9677E-01 | 3.7993E-01 | -3.7308E-01 | 2.3806E-01 | -1.0202E-01 | 2.8453E-02 | -3.692E-03 |
| 10 | -89.998 | -1.1934E-01 | 1.112E-01 | -4.2471E-02 | -9.3641E-03 | 1.0396E-02 | -1.8507E-03 | 0 |
| 11 | -5.1001 | -1.9806E-01 | 2.247E-01 | -2.0792E-01 | 1.3214E-01 | -4.5969E-02 | 8.0454E-03 | -5.6219E-04 |
| 12 | -90 | -9.7791E-02 | 2.5093E-02 | -1.1595E-03 | -1.7275E-04 | -7.2184E-06 | 5.2195E-06 | -3.3385E-07 |
| 13 | -5.3678 | -6.6034E-02 | 2.6944E-02 | -8.2081E-03 | 1.6557E-03 | -2.1373E-04 | 1.5562E-05 | -4.7483E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.488 | mm | 0.014 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.6 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
