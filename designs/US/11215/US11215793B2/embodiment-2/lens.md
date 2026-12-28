# Wide-angle lens, 6 elements, 3.146 mm, f/2.4

- lens: US11215793B2/embodiment-2
- source: US11215793B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.146
- f_number: 2.4
- half_field_deg: 45.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.146 mm at f/2.4, with a half field of 45.7
degrees.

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
- Half field: 45.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 2.908 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 4.279 | 0.035 | air | 2 in the patent, asphere |
| 4 | 3.435 | 0.359 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 9.462 | 0.129 | air | 4 in the patent, asphere |
| 6 | 1.725 | 0.23 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 1.962 | 0.313 | air | 6 in the patent, asphere |
| 8 | -5.915 | 0.442 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.759 | 0.212 | air | 8 in the patent, asphere |
| 10 | -0.811 | 0.365 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.609 | 0.034 | air | 10 in the patent, asphere |
| 12 | 1.012 | 0.918 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.227 | 0.929 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.55198 | -6.9664E-02 | 1.0608E-01 | -8.5805E-01 | 8.9321E-01 | 1.6196E+00 | -4.3488E+00 | 2.4393E+00 |
| 3 | 21.566 | 1.5119E-01 | -2.1504E-01 | -1.5312E+00 | -2.7024E-01 | 4.9115E+00 | -9.3518E-01 | -5.5274E+00 |
| 4 | 10.737 | 2.2975E-01 | -2.8495E-01 | -7.4309E-01 | -9.8265E-01 | 1.6378E+00 | 4.3209E+00 | -6.7999E+00 |
| 5 | 0 | -1.8336E-01 | 1.9568E-01 | -3.2366E-01 | -9.9404E-02 | 1.4561E-01 | -1.7131E-01 | 4.7755E-01 |
| 6 | -4.9497 | -1.144E-01 | -5.5237E-02 | -1.2798E-01 | 8.0099E-02 | 2.0643E-01 | 1.5527E-01 | -2.1508E-01 |
| 7 | 0.74722 | -7.34E-02 | -1.4854E-01 | -9.9644E-03 | 1.1595E-01 | 1.761E-02 | -4.8623E-02 | -1.5472E-02 |
| 8 | 0 | -1.29E-01 | 9.8906E-02 | 2.9235E-02 | -3.9268E-02 | -7.6745E-03 | 1.125E-01 | -1.2034E-01 |
| 9 | 1.4324 | -1.0054E-01 | 8.5614E-02 | 2.3355E-02 | 6.5159E-03 | 1.7523E-02 | 1.514E-02 | 9.0912E-03 |
| 10 | -5.8368 | -3.0517E-02 | -7.2127E-03 | 2.3166E-02 | -1.7235E-02 | -1.327E-02 | -2.2428E-03 | 6.4117E-03 |
| 11 | -4.4144 | 6.2091E-02 | -1.9845E-02 | -2.0255E-03 | 8.7936E-04 | 3.6177E-04 | 1.0362E-04 | -5.3696E-05 |
| 12 | -6.7459 | -7.5786E-02 | 1.1367E-02 | 1.3241E-04 | -4.7642E-05 | -5.9292E-06 | -1.7122E-06 | 2.9654E-07 |
| 13 | -4.1024 | -4.6513E-02 | 8.7472E-03 | -1.1622E-03 | 4.8906E-05 | 6.6146E-07 | 1.2644E-08 | -1.0945E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.146 | mm | 0.0126 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.7 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
