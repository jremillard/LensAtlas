# Miniature camera lens, 6 elements, 3.8 mm, f/2.1

- lens: US10409040B2/embodiment-1
- source: US10409040B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.1
- half_field_deg: 38.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/2.1, with a half field of 38.22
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
- Half field: 38.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.784 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.947 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.894 | 0.514 | 1.5935 / 67 | 3 in the patent, element 2, asphere |
| 5 | -17.449 | 0.685 | air | 4 in the patent, asphere |
| 6 | -11.354 | 0.482 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 6.132 | 0.207 | air | 6 in the patent, asphere |
| 8 | -2.517 | 0.483 | 1.713 / 53.94 | 7 in the patent, element 4, asphere |
| 9 | -1.501 | 0.035 | air | 8 in the patent, asphere |
| 10 | 3.591 | 0.378 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | 11.035 | 0.9 | air | 10 in the patent, asphere |
| 12 | -3.412 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 3.817 | 0.172 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.759 | -1.7538E-02 | -6.1263E-02 | -3.2545E-02 | 7.3643E-02 | 2.8112E-02 | -1.0927E-01 | 5.6196E-02 |
| 3 | -12.721 | -8.221E-02 | -1.0484E-02 | -3.029E-02 | 9.5054E-02 | -5.9283E-02 | -1.443E-02 | 2.0418E-02 |
| 4 | -8.4865 | 1.8393E-02 | 4.7572E-02 | -1.52E-02 | 1.632E-02 | -1.3759E-02 | 1.9541E-03 | 1.1315E-03 |
| 5 | 0 | -1.6084E-02 | 3.0992E-02 | -4.8639E-03 | -1.4276E-02 | 1.9829E-02 | -1.6693E-02 | 4.4913E-03 |
| 6 | 0 | -1.8343E-01 | 4.5216E-03 | 5.4096E-02 | -8.5606E-02 | 1.1488E-03 | 7.6788E-02 | -4.1816E-02 |
| 7 | 0 | -1.5321E-01 | 4.8501E-02 | -1.6788E-02 | 6.574E-03 | 2.3141E-03 | -2.082E-03 | 3.3761E-04 |
| 8 | 1.875 | 2.6376E-02 | 3.2749E-03 | 2.1041E-02 | 7.7683E-04 | -2.9904E-03 | -5.4233E-04 | 4.6415E-04 |
| 9 | -2.8606 | -6.0706E-02 | 2.06E-02 | 9.7415E-03 | -1.7873E-03 | -1.4872E-04 | 3.1143E-04 | -1.6361E-04 |
| 10 | 0 | -1.4318E-02 | 1.0526E-03 | -8.1482E-04 | -1.3633E-04 | 4.6664E-05 | 9.289E-06 | -5.5436E-06 |
| 11 | 0 | -8.7765E-03 | 5.7475E-03 | -8.7856E-04 | -1.4301E-06 | -2.7698E-05 | -3.9416E-06 | 1.0071E-06 |
| 12 | -0.16581 | -4.75E-02 | 1.0982E-02 | 6.9933E-04 | -1.7493E-04 | -2.8324E-05 | -2.0005E-06 | 1.242E-06 |
| 13 | -19.737 | -3.8297E-02 | 7.459E-03 | -5.6031E-04 | -3.991E-05 | 9.5031E-08 | 5.2721E-07 | 1.5604E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.22 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
