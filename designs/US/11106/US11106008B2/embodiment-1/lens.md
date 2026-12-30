# Miniature camera lens, 7 elements, 4.085 mm, f/1.6

- lens: US11106008B2/embodiment-1
- source: US11106008B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.085
- f_number: 1.6
- half_field_deg: 39.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.085 mm at f/1.6, with a half field of
39.41 degrees.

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
- Half field: 39.405 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.301 | air | stop in the patent, stop |
| 2 | 2.157 | 0.427 | 1.5473 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 5.539 | 0.101 | air | 2 in the patent, asphere |
| 4 | 10.037 | 0.47 | 1.5473 / 55.81 | 3 in the patent, element 2, asphere |
| 5 | -30.081 | 0.037 | air | 4 in the patent, asphere |
| 6 | 2.722 | 0.223 | 1.6464 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 1.898 | 0.447 | air | 6 in the patent, asphere |
| 8 | 7.644 | 0.382 | 1.5473 / 55.81 | 7 in the patent, element 4, asphere |
| 9 | -4.777 | 0.234 | air | 8 in the patent, asphere |
| 10 | -1.203 | 0.391 | 1.6464 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | -1.619 | 0.076 | air | 10 in the patent, asphere |
| 12 | 1.637 | 0.593 | 1.5473 / 55.81 | 11 in the patent, element 6, asphere |
| 13 | 1.937 | 0.898 | air | 12 in the patent, asphere |
| 14 | -1.331 | 0.419 | 1.7114 / 30.23 | 13 in the patent, element 7, asphere |
| 15 | -1.628 | 0.249 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.143 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.72913 | -2.2884E-02 | 2.6694E-02 | -8.0081E-02 | 1.0172E-01 | -6.9408E-02 | 2.2144E-02 | 3.134E-04 |
| 3 | -64.716 | -2.4248E-02 | 1.3695E-03 | 1.6239E-02 | 3.9448E-03 | -3.2556E-04 | -5.1917E-04 | -2.583E-04 |
| 4 | 54.768 | -1.2239E-02 | 2.0427E-02 | 2.2675E-02 | -2.746E-02 | 2.3524E-02 | -6.9357E-03 | -6.1705E-03 |
| 5 | 122.76 | -2.9944E-02 | 1.0595E-01 | -1.7849E-01 | 1.231E-01 | -4.482E-02 | 9.8413E-03 | -2.0261E-03 |
| 6 | -6.3652 | -1.9123E-01 | 2.1014E-01 | -3.0303E-01 | 2.8511E-01 | -1.4826E-01 | 2.2639E-02 | 2.0878E-02 |
| 7 | 1.557 | -2.6394E-01 | 2.3577E-01 | -3.8367E-01 | 4.538E-01 | -3.6676E-01 | 1.5221E-01 | -1.8293E-02 |
| 8 | -147.65 | -3.1759E-02 | -2.6821E-02 | 7.2839E-03 | 3.4437E-02 | -2.7677E-02 | -2.2088E-03 | 4.8661E-03 |
| 9 | -57.121 | -3.0951E-02 | 5.0059E-02 | -9.2338E-02 | 2.9609E-02 | 2.3531E-02 | -1.2448E-02 | -5.6424E-05 |
| 10 | -7.3818 | 1.119E-01 | -1.2791E-03 | -1.0348E-01 | 1.2535E-01 | -6.7761E-02 | 9.6758E-03 | 5.7628E-04 |
| 11 | -3.2877 | 1.2427E-01 | -9.0109E-02 | 7.6709E-02 | -3.826E-02 | 1.0419E-02 | -2.139E-03 | 1.0299E-04 |
| 12 | -14.876 | -9.9022E-04 | -8.3396E-02 | 6.3112E-02 | -2.8741E-02 | 6.7709E-03 | -5.0284E-04 | -1.0669E-04 |
| 13 | -21.018 | -1.8349E-02 | -2.8139E-02 | 9.9696E-03 | -9.7517E-04 | -1.2115E-04 | -1.9238E-05 | 1.02E-06 |
| 14 | -5.1503 | -1.8177E-01 | 8.2246E-02 | -1.5065E-02 | 1.3463E-03 | -4.8113E-05 | -5.715E-06 | 1.2416E-07 |
| 15 | -10.565 | -1.4874E-01 | 8.2972E-02 | -2.7406E-02 | 6.0534E-03 | -8.3622E-04 | 6.5151E-05 | -2.7697E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.0059E-03 | -1.6805E-04 |
| 3 | -5.7879E-05 | -1.8654E-04 |
| 4 | 3.391E-03 | -5.547E-04 |
| 5 | -3.1138E-04 | 2.9352E-04 |
| 6 | -1.2571E-02 | 1.8344E-03 |
| 7 | 5.6797E-03 | -9.2982E-03 |
| 8 | 4.2597E-03 | -2.2369E-03 |
| 9 | -4.3853E-03 | 3.4712E-03 |
| 10 | 7.9907E-04 | -6.1809E-05 |
| 11 | 4.0116E-05 | 1.8647E-05 |
| 12 | -3.4942E-05 | 1.9618E-05 |
| 13 | 8.9039E-07 | 1.967E-07 |
| 14 | 1.5727E-08 | 1.4219E-08 |
| 15 | 8.1822E-08 | -2.6781E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.085 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.405 deg | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 3 of the 4 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For example,
  1.7114 is the glass or plastic with 1.70591 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
