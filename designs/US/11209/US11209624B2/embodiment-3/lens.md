# Miniature camera lens, 6 elements, 3.837 mm, f/2.04

- lens: US11209624B2/embodiment-3
- source: US11209624B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.837
- f_number: 2.04
- half_field_deg: 40.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.837 mm at f/2.04, with a half field
of 40.09 degrees.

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
- Half field: 40.085 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.876 | 0.325 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 2.71 | 0.096 | air | 2 in the patent, asphere |
| 4 | 3.831 | 0.538 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.615 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.215 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.701 | 0.48 | air | 6 in the patent, asphere |
| 8 | 107.141 | 0.313 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 11.99 | 0.3 | air | 8 in the patent, asphere |
| 10 | -7.823 | 0.614 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.213 | 0.459 | air | 10 in the patent, asphere |
| 12 | -8.888 | 0.456 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.565 | 0.736 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0382 | -9.2418E-03 | -3.9236E-02 | 1.573E-03 | -1.522E-02 | -2.2662E-02 | 1.3887E-02 | 3.9666E-03 |
| 3 | -3.3088 | -1.9265E-02 | -4.035E-02 | -2.9544E-02 | -6.5107E-03 | 9.5505E-03 | 8.7858E-03 | -1.9289E-03 |
| 4 | -1.517 | 9.1929E-04 | 6.1079E-03 | -1.4338E-02 | 1.0204E-02 | 1.0893E-02 | 2.5191E-03 | -6.2888E-03 |
| 5 | -89.659 | -4.2375E-02 | 6.1889E-03 | 1.2313E-02 | 1.3517E-03 | -1.071E-04 | -3.6345E-03 | -1.0933E-03 |
| 6 | 0 | -8.6897E-02 | -4.289E-03 | -1.8976E-03 | -3.9705E-03 | 7.9776E-03 | 1.268E-02 | -9.9575E-03 |
| 7 | -8.188 | 4.3139E-02 | -2.1429E-02 | -1.717E-02 | 2.4768E-02 | 1.0383E-02 | -1.6747E-02 | 6.2914E-03 |
| 8 | 0 | -1.5403E-01 | 7.1396E-02 | 1.1748E-02 | -1.7804E-02 | 7.7078E-04 | 9.6881E-03 | -5.9674E-03 |
| 9 | 0 | -1.7776E-01 | 5.9979E-02 | -1.0839E-02 | 2.241E-03 | 3.0866E-03 | 5.7631E-04 | -1.1431E-03 |
| 10 | 0 | -5.9311E-02 | -1.5903E-02 | 7.2843E-03 | -1.5764E-03 | -3.307E-04 | 3.3543E-04 | -2.0958E-04 |
| 11 | -3.2964 | -4.2158E-02 | 1.7686E-02 | -2.6583E-03 | -1.038E-03 | 4.3348E-07 | 4.0378E-05 | 1.6514E-05 |
| 12 | 0 | -2.0022E-02 | 2.3488E-03 | 2.092E-04 | 3.2463E-07 | -2.5419E-06 | -6.1203E-07 | 6.9659E-08 |
| 13 | -7.7396 | -3.1324E-02 | 5.4892E-03 | -7.1898E-04 | 2.4088E-05 | 1.9437E-06 | -1.2115E-07 | 5.7352E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.837 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.085 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
