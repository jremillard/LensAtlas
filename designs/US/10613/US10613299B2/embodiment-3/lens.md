# Miniature camera lens, 6 elements, 3.803 mm, f/2.1

- lens: US10613299B2/embodiment-3
- source: US10613299B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.803
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.803 mm at f/2.1, with a half field of
38.23 degrees.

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
- Half field: 38.225 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.016 | 0.24 | 1.9229 / 20.88 | 1 in the patent, element 1, asphere |
| 3 | 1.434 | 0.05 | air | 2 in the patent, asphere |
| 4 | 1.359 | 0.624 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -14.154 | 0.498 | air | 4 in the patent, asphere |
| 6 | 5.896 | 0.211 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 3.371 | 0.332 | air | 6 in the patent, asphere |
| 8 | -2.128 | 0.584 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.327 | 0.035 | air | 8 in the patent, asphere |
| 10 | 9.911 | 0.462 | 1.882 / 37.22 | 9 in the patent, element 5, asphere |
| 11 | -251.367 | 0.649 | air | 10 in the patent, asphere |
| 12 | -2.886 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 3.092 | 0.19 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.367 | 4.1563E-02 | -6.9776E-02 | -6.114E-02 | 1.0157E-01 | 1.9652E-02 | -1.4043E-01 | 8.0547E-02 |
| 3 | -8.1833 | 3.641E-02 | -2.9444E-02 | -1.3131E-01 | 1.063E-01 | 3.2341E-02 | -8.7878E-02 | 4.1445E-02 |
| 4 | -7.4579 | 1.3092E-01 | 5.3152E-03 | -7.7285E-02 | 6.3922E-02 | 1.1518E-02 | -2.5121E-02 | 4.559E-03 |
| 5 | 0 | -3.8749E-02 | 2.5202E-02 | 4.2027E-02 | -2.7929E-02 | 4.762E-03 | -1.2179E-02 | 2.2511E-03 |
| 6 | -37.555 | -2.8964E-01 | 1.7223E-02 | 5.0649E-02 | -1.0176E-01 | 3.5708E-02 | 1.4104E-01 | -1.0944E-01 |
| 7 | -15.773 | -2.0875E-01 | 4.7881E-02 | -2.6756E-02 | 4.0085E-03 | 1.8882E-02 | 4.7143E-03 | -5.0193E-04 |
| 8 | 1.918 | 5.0224E-02 | -8.4401E-03 | -1.3159E-02 | -2.1764E-03 | 1.9737E-03 | 6.0462E-03 | 5.6113E-03 |
| 9 | -2.2141 | -6.2602E-02 | 2.0191E-02 | 9.811E-03 | -1.8583E-03 | -7.101E-04 | 3.4621E-04 | 9.4434E-05 |
| 10 | 0 | -3.9372E-02 | 1.3343E-02 | -1.6545E-03 | -7.3349E-04 | 6.7832E-05 | 4.0915E-05 | -9.3459E-06 |
| 11 | 0 | -2.0898E-02 | 1.24E-03 | 9.2098E-04 | -9.165E-05 | -4.6299E-05 | -5.6154E-06 | 2.7418E-06 |
| 12 | -5.6216 | -5.7553E-02 | 5.3114E-03 | 1.0581E-03 | 4.2995E-05 | 7.4537E-06 | -1.0879E-06 | -6.979E-07 |
| 13 | -15.965 | -3.8418E-02 | 4.3715E-03 | -4.8607E-05 | -4.1205E-05 | -3.5144E-06 | 4.1445E-07 | 3.303E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.803 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.225 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
