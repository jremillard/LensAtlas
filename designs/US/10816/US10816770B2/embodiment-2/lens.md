# Miniature camera lens, 6 elements, 3.618 mm, f/2.05

- lens: US10816770B2/embodiment-2
- source: US10816770B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.618
- f_number: 2.05
- half_field_deg: 39.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.618 mm at f/2.05, with a half field
of 39.05 degrees.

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
- Half field: 39.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.755 | 0.215 | 1.9229 / 18.9 | 1 in the patent, element 1, asphere |
| 3 | 1.396 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.377 | 0.543 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.552 | 0.18 | air | 4 in the patent, asphere |
| 6 | 3.015 | 0.22 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.954 | 0.342 | air | 6 in the patent, asphere |
| 8 | -4.552 | 0.363 | 1.755 / 52.32 | 7 in the patent, element 4, asphere |
| 9 | -2.442 | 0.36 | air | 8 in the patent, asphere |
| 10 | -0.916 | 0.313 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.178 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.91 | 0.959 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.356 | 0.827 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.39404 | -1.079E-01 | 2.3875E-02 | -4.1259E-02 | -2.5507E-02 | -3.1932E-03 | 8.8745E-02 | -5.854E-02 |
| 3 | -2.857 | -1.5509E-01 | 1.6866E-01 | -7.824E-02 | -2.687E-01 | 1.2953E-01 | 3.953E-01 | -3.1554E-01 |
| 4 | 0.58994 | -2.5765E-01 | 3.0721E-01 | -2.1883E-01 | -1.679E-01 | 1.4852E-01 | 1.9535E-01 | -2.1434E-01 |
| 5 | -50 | -1.0821E-01 | 6.5991E-02 | -3.9488E-02 | -3.063E-02 | 3.5594E-02 | -5.0062E-02 | 3.1842E-02 |
| 6 | -5.0154 | -2.0234E-01 | -5.5099E-02 | -1.2994E-02 | 9.4744E-02 | 1.1084E-02 | -1.3473E-01 | 1.4658E-01 |
| 7 | -2.9279 | -1.039E-01 | -7.1767E-02 | 7.0802E-02 | 1.0343E-01 | -7.7926E-02 | -1.0175E-01 | 1.2504E-01 |
| 8 | 0 | -1.0281E-01 | 1.6022E-02 | 1.8823E-02 | -7.7228E-03 | 6.837E-03 | 1.3392E-02 | -3.3506E-02 |
| 9 | 2.4588 | -8.6293E-02 | 4.0816E-02 | 1.682E-02 | 2.1155E-03 | 3.2082E-03 | 1.7042E-03 | -2.5415E-03 |
| 10 | -4.2581 | -6.9417E-02 | 4.2967E-03 | -2.7214E-04 | -1.8404E-03 | -1.7948E-03 | -8.4028E-04 | 1.1101E-03 |
| 11 | -3.3973 | 9.4616E-03 | -2.5388E-02 | 1.32E-03 | 1.362E-03 | 3.9172E-04 | 1.2217E-04 | -1.0754E-04 |
| 12 | -13.309 | -1.0628E-01 | 1.7274E-02 | 2.1148E-04 | -4.4407E-05 | 8.2368E-06 | -4.9793E-06 | -1.5333E-07 |
| 13 | -5.9843 | -4.258E-02 | 8.3964E-03 | -1.2393E-03 | 7.2431E-05 | -2.8774E-06 | 1.8696E-07 | 1.5096E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.618 | mm | 0.0145 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.05 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
