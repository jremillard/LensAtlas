# Miniature camera lens, 6 elements, 3.341 mm, f/2

- lens: US10871633B2/embodiment-3
- source: US10871633B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.341
- f_number: 2
- half_field_deg: 41.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.341 mm at f/2, with a half field of
41.24 degrees.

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
- Half field: 41.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.596 | 0.21 | 1.661 / 20.373 | 1 in the patent, element 1, asphere |
| 3 | 1.255 | 0.101 | air | 2 in the patent, asphere |
| 4 | 2.157 | 0.375 | 1.883 / 40.765 | 3 in the patent, element 2, asphere |
| 5 | 4.429 | 0.114 | air | 4 in the patent, asphere |
| 6 | 2.62 | 0.374 | 1.564 / 60.667 | 5 in the patent, element 3, asphere |
| 7 | 20.606 | 0.323 | air | 6 in the patent, asphere |
| 8 | -5.445 | 0.462 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.181 | 0.249 | air | 8 in the patent, asphere |
| 10 | -0.721 | 0.358 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.142 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.674 | 1.019 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.717 | 0.774 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3087 | -1.3001E-01 | 1.0568E-01 | -2.0905E-01 | -1.8617E-02 | 1.802E-01 | 1.3428E-01 | -2.0629E-01 |
| 3 | -2.2143 | -1.2361E-01 | 2.395E-01 | -1.7427E-01 | -3.6789E-01 | 1.976E-01 | 6.7982E-01 | -5.4028E-01 |
| 4 | 2.8874 | -1.2495E-01 | 2.0366E-01 | -1.1059E-01 | -9.9395E-02 | -3.8792E-03 | 1.3577E-02 | 4.6276E-02 |
| 5 | -127.55 | 1.4465E-02 | -4.0822E-02 | 1.3611E-01 | 7.3203E-02 | -2.619E-01 | -2.6287E-01 | 3.5966E-01 |
| 6 | 0.13871 | -1.4936E-01 | 1.9607E-01 | -1.4058E-01 | -3.9867E-02 | 8.0902E-03 | 4.2666E-02 | -1.9137E-01 |
| 7 | -27.896 | -9.2055E-02 | -3.9066E-02 | -3.0925E-02 | -9.1345E-03 | -3.252E-02 | -3.1375E-02 | -4.8792E-03 |
| 8 | 30.224 | -1.7665E-01 | -5.4458E-02 | -3.2127E-02 | -3.5977E-02 | 8.1928E-02 | 8.4293E-02 | -3.001E-02 |
| 9 | 2.71 | -7.4383E-02 | 3.6894E-03 | 8.0285E-03 | 7.9346E-03 | 3.8698E-02 | 2.8743E-02 | -3.1584E-02 |
| 10 | -3.1619 | -6.7535E-02 | -1.0648E-02 | -8.2669E-03 | 1.4213E-02 | 9.6052E-03 | -6.6607E-03 | -9.9269E-03 |
| 11 | -2.9969 | -6.1822E-03 | -1.052E-02 | 6.001E-03 | 1.8839E-03 | 6.1217E-04 | 5.4579E-04 | -1.2505E-04 |
| 12 | -11.142 | -1.1543E-01 | 1.6859E-02 | 1.0682E-03 | 6.6869E-05 | -2.6672E-05 | -1.9321E-05 | 3.2327E-06 |
| 13 | -4.955 | -5.6249E-02 | 1.3333E-02 | -2.2589E-03 | 1.512E-04 | 2.2782E-06 | -6.2316E-07 | -2.0678E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.341 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.24 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
