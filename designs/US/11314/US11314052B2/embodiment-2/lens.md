# Miniature camera lens, 6 elements, 3.772 mm, f/2.1

- lens: US11314052B2/embodiment-2
- source: US11314052B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.772
- f_number: 2.1
- half_field_deg: 40.62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.772 mm at f/2.1, with a half field of
40.62 degrees.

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
- Half field: 40.62 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 11.07 | 0.205 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 18.357 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.717 | 0.659 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -31.024 | 0.04 | air | 4 in the patent, asphere |
| 6 | -88.163 | 0.22 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 3.47 | 0.325 | air | 6 in the patent, asphere |
| 8 | 4.156 | 0.242 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 5.454 | 0.426 | air | 8 in the patent, asphere |
| 10 | -4.061 | 0.597 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.172 | 0.504 | air | 10 in the patent, asphere |
| 12 | -4.004 | 0.308 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.657 | 0.735 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.264E-02 | 1.0766E-01 | -5.6949E-02 | 8.5429E-04 | 2.696E-02 | -1.4755E-02 | 9.1346E-04 |
| 3 | 0 | 9.9834E-03 | 6.8271E-02 | 3.5414E-02 | -5.3663E-02 | -2.0905E-03 | 2.2684E-02 | -3.177E-04 |
| 4 | -0.16716 | 4.0701E-02 | -2.9471E-02 | 3.0271E-02 | -3.2432E-02 | -2.4972E-02 | 4.0005E-02 | -4.612E-02 |
| 5 | 0 | -1.2028E-01 | 1.3E-01 | -1.8437E-01 | 2.2841E-02 | 5.5094E-02 | -2.7251E-04 | -2.4024E-02 |
| 6 | -100 | -6.1587E-02 | 2.0814E-01 | -2.0756E-01 | -2.5431E-02 | 6.2286E-02 | 1.2932E-01 | -7.721E-02 |
| 7 | -0.71696 | 3.5005E-02 | 6.801E-02 | 6.4795E-02 | -6.6561E-02 | -1.8421E-01 | 2.7222E-01 | -3.1351E-02 |
| 8 | -0.86976 | -1.2965E-01 | 3.2528E-02 | 2.2345E-02 | -2.9895E-02 | 9.8886E-03 | 2.4395E-02 | -2.5783E-02 |
| 9 | -1.2753 | -1.0607E-01 | 2.7223E-02 | -2.6578E-02 | 2.7844E-02 | 2.3808E-03 | -5.6733E-04 | -2.9365E-03 |
| 10 | 7.004 | 1.1127E-02 | -2.4061E-02 | 3.9945E-02 | -4.4457E-02 | 1.8215E-02 | -6.4751E-04 | -2.9972E-04 |
| 11 | -3.7409 | -4.7135E-02 | 2.9905E-02 | 1.4138E-02 | -1.2243E-02 | 1.745E-03 | 2.868E-04 | -8.8411E-05 |
| 12 | -35.204 | -9.6468E-02 | 4.1015E-02 | -7.6336E-03 | 6.5661E-04 | -1.1845E-05 | -3.5771E-06 | 3.8503E-07 |
| 13 | -10.198 | -6.6874E-02 | 2.4406E-02 | -6.4196E-03 | 8.5022E-04 | -1.9705E-05 | -8.0752E-06 | 6.6237E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.772 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.62 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
