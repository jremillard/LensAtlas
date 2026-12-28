# Miniature camera lens, 6 elements, 3.238 mm, f/2.15

- lens: US11204486B2/embodiment-1
- source: US11204486B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.238
- f_number: 2.15
- half_field_deg: 44.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.238 mm at f/2.15, with a half field
of 44.66 degrees.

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
- Half field: 44.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 3.759 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 5.288 | 0.035 | air | 2 in the patent, asphere |
| 4 | 3.098 | 0.65 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -6.663 | 0.256 | air | 4 in the patent, asphere |
| 6 | 4.743 | 0.214 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 5.139 | 0.307 | air | 6 in the patent, asphere |
| 8 | -0.834 | 0.22 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -1.325 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.96 | 0.791 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -4.724 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.639 | 0.747 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.163 | 0.903 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.3918 | -5.9779E-02 | 1.2034E-01 | -2.2867E-01 | -2.7038E-02 | 1.0909E-01 | 5.3799E-01 | -5.4295E-01 |
| 3 | 17.743 | 1.7757E-02 | 1.3152E-01 | -4.68E-01 | -1.3138E-01 | 5.3629E-01 | 1.3864E+00 | -1.0604E+00 |
| 4 | -7.5912 | 5.0571E-02 | 3.8548E-02 | -3.4948E-01 | -2.649E-01 | 2.905E-01 | 2.0032E+00 | -1.4314E+00 |
| 5 | 0 | -1.8477E-01 | -7.9673E-02 | 8.0346E-02 | 7.2899E-02 | -6.9195E-02 | -1.0814E-01 | 3.2038E-01 |
| 6 | -7.5225 | -1.778E-01 | -1.8313E-01 | -1.6659E-02 | 1.1096E-01 | 4.4221E-01 | 3.4597E-01 | -6.912E-01 |
| 7 | 1.8279 | -3.3603E-02 | -1.0566E-01 | 1.0277E-01 | 1.8416E-01 | -1.0597E-01 | -2.9312E-01 | 2.5142E-01 |
| 8 | -2.3932 | 8.8052E-02 | 2.028E-01 | 1.3355E-01 | -1.1253E-01 | -2.5491E-01 | -6.0691E-02 | 1.5038E-01 |
| 9 | -3.7921 | -7.0166E-02 | 1.4912E-01 | 1.2992E-02 | -1.9726E-02 | -1.8466E-02 | -2.0888E-02 | 1.5468E-02 |
| 10 | 0 | -4.9358E-02 | -1.8324E-03 | -4.6966E-05 | -4.9417E-03 | -9.3778E-04 | 1.3361E-03 | -4.3652E-04 |
| 11 | 0 | 8.6999E-02 | -3.2717E-02 | -4.0884E-04 | 1.2136E-03 | -2.5305E-05 | -7.7E-05 | 1.1133E-05 |
| 12 | -8.0807 | -7.8077E-02 | 1.2681E-02 | 3.4595E-05 | -8.3525E-05 | -7.036E-06 | 9.5434E-07 | 0 |
| 13 | -4.2204 | -4.8542E-02 | 8.1739E-03 | -1.0526E-03 | 6.7481E-05 | 1.0003E-06 | -9.2468E-08 | -1.794E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.238 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.66 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
