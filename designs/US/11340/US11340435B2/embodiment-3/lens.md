# Miniature camera lens, 6 elements, 3.332 mm, f/1.8

- lens: US11340435B2/embodiment-3
- source: US11340435B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.332
- f_number: 1.8
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.332 mm at f/1.8, with a half field of 42.8 degrees.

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
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.229 | air | stop in the patent, stop |
| 2 | 2.05 | 0.353 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.134 | 0.085 | air | 2 in the patent, asphere |
| 4 | 2.068 | 0.363 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.912 | 0.231 | air | 4 in the patent, asphere |
| 6 | 5.258 | 0.508 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -15.646 | 0.221 | air | 6 in the patent, asphere |
| 8 | 5.879 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.63 | 0.142 | air | 8 in the patent, asphere |
| 10 | 13.173 | 1.145 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.977 | 0.182 | air | 10 in the patent, asphere |
| 12 | 8.215 | 0.48 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.846 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.274 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.80355 | -1.1896E-02 | 2.276E-02 | 1.6055E-02 | -3.8478E-02 | 3.6189E-02 | 0 | 0 |
| 3 | -16.637 | -1.9459E-01 | 4.0809E-01 | -4.6095E-01 | 3.3905E-01 | -1.0792E-01 | 0 | 0 |
| 4 | 0.78072 | -3.33E-01 | 3.1726E-01 | -1.9766E-01 | -7.603E-02 | 2.2821E-01 | -1.3931E-01 | 0 |
| 5 | -0.81584 | -1.1809E-01 | -4.7495E-03 | 2.4035E-01 | -4.3359E-01 | 3.3952E-01 | -1.1778E-01 | 0 |
| 6 | 18.472 | -2.9254E-02 | -3.6039E-02 | -4.7478E-02 | 8.0904E-02 | -7.9782E-02 | 0 | 0 |
| 7 | -90 | -2.1789E-02 | -2.0765E-01 | 5.2594E-01 | -1.0219E+00 | 1.0818E+00 | -6.1122E-01 | 1.4402E-01 |
| 8 | 17.296 | -2.1262E-01 | -9.3293E-02 | 3.4482E-01 | -5.6858E-01 | 4.147E-01 | -1.0414E-01 | 0 |
| 9 | -17.118 | -1.1263E-01 | 2.4965E-02 | 2.521E-02 | -6.5219E-02 | 5.1301E-02 | -1.5584E-02 | 1.5222E-03 |
| 10 | -90 | -3.212E-02 | 4.315E-02 | -4.109E-02 | 2.2919E-02 | -6.789E-03 | 7.9115E-04 | 0 |
| 11 | -4.9673 | -1.9915E-01 | 2.4351E-01 | -2.297E-01 | 1.4099E-01 | -4.6875E-02 | 7.8005E-03 | -5.1409E-04 |
| 12 | -59.739 | -1.6022E-01 | 6.8161E-02 | -2.3279E-02 | 7.4708E-03 | -1.5352E-03 | 1.6368E-04 | -6.9621E-06 |
| 13 | -4.4422 | -8.0604E-02 | 3.6688E-02 | -1.1652E-02 | 2.3833E-03 | -3.0312E-04 | 2.1597E-05 | -6.5111E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.332 | mm | 0.0133 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.8 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
