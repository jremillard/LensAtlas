# Miniature camera lens, 6 elements, 4.117 mm, f/2.19

- lens: US10871631B2/embodiment-3
- source: US10871631B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.117
- f_number: 2.19
- half_field_deg: 43.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.117 mm at f/2.19, with a half field
of 43.19 degrees.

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
- Half field: 43.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.14 | 0.419 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 10.446 | 0.035 | air | 2 in the patent, asphere |
| 4 | 4.51 | 0.333 | 1.9229 / 18.9 | 3 in the patent, element 2, asphere |
| 5 | 3.542 | 0.357 | air | 4 in the patent, asphere |
| 6 | -4.12 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -12.095 | 0.073 | air | 6 in the patent, asphere |
| 8 | 6.185 | 0.53 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -13.569 | 0.665 | air | 8 in the patent, asphere |
| 10 | 10.76 | 0.606 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.193 | 0.834 | air | 10 in the patent, asphere |
| 12 | -1.535 | 0.295 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.769 | 0.136 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.036751 | 1.2763E-02 | 9.5381E-03 | -1.2592E-02 | 1.548E-02 | -3.0713E-03 | -1.2895E-03 | 4.0992E-03 |
| 3 | -100.78 | 1.8512E-03 | -1.9387E-03 | 2.0084E-02 | 4.9803E-03 | -9.9459E-04 | 6.3646E-03 | 1.5013E-03 |
| 4 | -12.892 | -2.831E-02 | -5.4877E-03 | 1.4006E-02 | 1.2882E-02 | 2.8519E-03 | -5.2619E-03 | -2.1415E-03 |
| 5 | 1.3753 | -5.8366E-02 | -9.1266E-03 | 3.0208E-04 | 1.3706E-03 | 5.7163E-03 | 3.7472E-03 | -7.794E-03 |
| 6 | 11.249 | -2.3798E-02 | -4.3205E-03 | -1.5306E-02 | 2.2606E-03 | 2.6912E-04 | -3.7356E-03 | 8.8398E-03 |
| 7 | 45.979 | -3.498E-02 | 4.5351E-02 | 1.7267E-02 | -1.9086E-02 | 1.6183E-03 | -3.5215E-03 | 2.997E-03 |
| 8 | 0.32475 | -9.7763E-02 | 5.2448E-02 | -2.4432E-03 | -2.394E-03 | -3.1707E-04 | -2.6807E-04 | 3.7796E-04 |
| 9 | 27.712 | -7.344E-02 | -5.091E-03 | -1.2534E-03 | 2.9635E-03 | -3.7053E-04 | 1.8814E-04 | 3.1491E-04 |
| 10 | 19.051 | -2.5786E-02 | 3.5275E-03 | -3.6787E-03 | 2.8572E-04 | 3.71E-06 | 2.0635E-06 | 1.6677E-06 |
| 11 | -0.37645 | 3.2287E-02 | 4.747E-03 | -1.8616E-03 | 2.5665E-04 | -1.8885E-06 | -3.1367E-07 | -2.1944E-07 |
| 12 | -2.9164 | -3.9948E-02 | 8.1136E-03 | 1.4528E-04 | -6.3495E-05 | -7.9454E-06 | 1.5464E-06 | -6.797E-08 |
| 13 | 3.6177 | -2.892E-02 | 3.1143E-03 | -2.8765E-04 | 7.3979E-06 | -3.9549E-06 | 7.5449E-07 | -4.1468E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.117 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.19 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
