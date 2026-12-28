# Miniature camera lens, 6 elements, 3.727 mm, f/2.03

- lens: US11209611B2/embodiment-1
- source: US11209611B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.727
- f_number: 2.03
- half_field_deg: 40.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.727 mm at f/2.03, with a half field
of 40.85 degrees.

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
- Half field: 40.855 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.364 | 0.254 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 3.072 | 0.033 | air | 2 in the patent, asphere |
| 4 | 3.479 | 0.64 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.709 | 0.03 | air | 4 in the patent, asphere |
| 6 | 4.441 | 0.315 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.964 | 0.482 | air | 6 in the patent, asphere |
| 8 | -3.591 | 0.317 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | -8.872 | 0.157 | air | 8 in the patent, asphere |
| 10 | -11.142 | 0.557 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.205 | 0.591 | air | 10 in the patent, asphere |
| 12 | -11.483 | 0.342 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.609 | 0.754 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7845 | -5.9778E-02 | -1.4968E-01 | 2.1117E-01 | -6.9214E-02 | -5.7631E-01 | 9.1222E-01 | -4.0878E-01 |
| 3 | 0.579 | -8.8263E-02 | -4.487E-02 | 2.3874E-03 | -2.3446E-02 | 1.7628E-02 | 3.7807E-02 | -3.4845E-02 |
| 4 | 5.8839 | 1.8581E-02 | 5.915E-02 | -6.2679E-02 | 3.9343E-02 | 1.3925E-02 | -2.9391E-02 | 1.021E-02 |
| 5 | 1.2066 | 8.3216E-03 | -2.3559E-02 | 3.8779E-02 | 9.7102E-03 | 7.7071E-04 | -1.508E-02 | 1.0647E-02 |
| 6 | 0 | -1.0772E-01 | -4.2994E-02 | 1.0471E-02 | 1.8769E-02 | 5.8492E-03 | -1.9214E-02 | 1.2523E-02 |
| 7 | -5.246 | 4.9374E-03 | -3.7826E-02 | 2.4473E-02 | 1.2736E-02 | -7.9028E-03 | -1.1559E-02 | 7.5471E-03 |
| 8 | -2.7808 | -1.2022E-01 | 5.6867E-02 | 1.9997E-03 | -5.8567E-03 | 7.1402E-03 | 1.9242E-02 | -1.5263E-02 |
| 9 | 0 | -1.9953E-01 | 2.1603E-02 | 1.3353E-02 | 1.0355E-04 | 3.7812E-04 | 1.796E-03 | 1.4607E-03 |
| 10 | 33.634 | -1.0309E-01 | -3.6067E-02 | 2.8237E-02 | 2.6773E-03 | -4.2425E-03 | -1.4493E-03 | 7.2644E-04 |
| 11 | -3.1496 | -4.2259E-02 | 2.2145E-02 | -1.9663E-03 | -2.0295E-03 | 4.525E-04 | 3.5686E-04 | -1.2055E-04 |
| 12 | 0 | -3.6556E-02 | 8.3083E-03 | -6.5638E-04 | 3.0674E-05 | -1.4048E-06 | -1.1417E-07 | 1.5284E-08 |
| 13 | -7.9388 | -3.5196E-02 | 5.7541E-03 | -7.4353E-04 | 3.507E-05 | -4.3467E-07 | -8.2759E-08 | 1.2177E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.727 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.855 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
