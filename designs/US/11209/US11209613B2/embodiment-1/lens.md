# Miniature camera lens, 6 elements, 3.224 mm, f/2.21

- lens: US11209613B2/embodiment-1
- source: US11209613B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.224
- f_number: 2.21
- half_field_deg: 44.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.224 mm at f/2.21, with a half field
of 44.82 degrees.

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
- Half field: 44.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop in the patent, stop |
| 2 | 1.823 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.108 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.922 | 0.413 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 9.402 | 0.18 | air | 4 in the patent, asphere |
| 6 | -2.498 | 0.233 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -2.572 | 0.315 | air | 6 in the patent, asphere |
| 8 | -3.446 | 0.404 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.965 | 0.195 | air | 8 in the patent, asphere |
| 10 | -0.773 | 0.289 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.243 | 0.044 | air | 10 in the patent, asphere |
| 12 | 1.044 | 0.876 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.13 | 0.987 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.5024 | -4.2689E-02 | 1.8773E-01 | -2.0745E-01 | -1.1863E+00 | 2.6157E-01 | 8.882E+00 | -1.1374E+01 |
| 3 | 4.7321 | 5.8914E-02 | 2.9298E-02 | -4.9699E-01 | 1.7174E-02 | 2.1259E+00 | 5.0722E+00 | -1.5949E+01 |
| 4 | -0.33183 | 7.5469E-02 | 9.8736E-02 | -2.943E-01 | -9.1687E-02 | 1.8067E+00 | 3.6024E+00 | -1.0544E+01 |
| 5 | -36.046 | -1.1174E-01 | -8.911E-02 | -3.9316E-01 | 3.6211E-01 | 4.2205E-01 | -1.9515E+00 | 4.6734E+00 |
| 6 | 5.5175 | -1.4494E-01 | -1.2983E-01 | -1.4421E-01 | -4.9163E-03 | 2.7311E-01 | 1.0332E+00 | 1.1053E+00 |
| 7 | 3.2149 | -4.2592E-02 | -3.9639E-02 | 7.4373E-02 | 9.46E-02 | -4.5419E-02 | -4.361E-02 | 2.3127E-01 |
| 8 | -6.0394 | -1.1674E-01 | 3.1577E-02 | 1.7961E-02 | -2.1893E-02 | 8.1895E-04 | 8.8295E-02 | -8.415E-02 |
| 9 | 1.3896 | -1.2603E-01 | 5.0178E-02 | 2.3227E-02 | 6.4746E-03 | 9.2807E-03 | 6.1061E-03 | 2.7377E-03 |
| 10 | -5.9985 | -4.3922E-02 | -1.1186E-02 | 3.7172E-03 | -9.5044E-04 | -4.7198E-03 | -2.2262E-03 | -3.9855E-04 |
| 11 | -5.6126 | 4.0254E-02 | -1.83E-02 | -1.1917E-03 | 3.6501E-04 | 2.0703E-04 | 6.7145E-05 | -2.243E-05 |
| 12 | -7.2013 | -7.4116E-02 | 1.1153E-02 | 1.2392E-04 | -4.6627E-05 | -5.2451E-06 | -2.0382E-06 | 3.3257E-07 |
| 13 | -4.7494 | -3.9356E-02 | 6.6666E-03 | -9.4709E-04 | 5.4342E-05 | -4.0911E-07 | -7.3082E-08 | 5.675E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.224 | mm | 0.0129 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.82 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
