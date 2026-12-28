# Wide-angle lens, 6 elements, 3.898 mm, f/2.2

- lens: US10712534B2/embodiment-3
- source: US10712534B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.898
- f_number: 2.2
- half_field_deg: 45.38
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.898 mm at f/2.2, with a half field of 45.38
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
- Half field: 45.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 2.283 | 0.408 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 8.503 | 0.037 | air | 2 in the patent, asphere |
| 4 | 4.315 | 0.215 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 3.611 | 0.402 | air | 4 in the patent, asphere |
| 6 | -5.001 | 0.221 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -33.938 | 0.047 | air | 6 in the patent, asphere |
| 8 | 10.019 | 0.526 | 1.7292 / 54.68 | 7 in the patent, element 4, asphere |
| 9 | -8.331 | 0.814 | air | 8 in the patent, asphere |
| 10 | 7.504 | 0.712 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.95 | 0.779 | air | 10 in the patent, asphere |
| 12 | -1.939 | 0.23 | 1.8208 / 42.71 | 11 in the patent, element 6, asphere |
| 13 | 6.853 | 0.111 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.042393 | 9.668E-04 | 1.3014E-03 | -5.1477E-03 | 5.5126E-03 | -6.9194E-03 | -2.312E-03 | 6.3683E-03 |
| 3 | 23.355 | -2.4397E-02 | -6.686E-03 | 2.0914E-02 | -8.5547E-03 | -4.3896E-03 | 1.9154E-03 | 9.0745E-03 |
| 4 | -14.221 | -1.9422E-02 | -1.2206E-02 | 1.357E-02 | 1.344E-02 | 3.8344E-03 | -4.1691E-04 | -2.9122E-03 |
| 5 | 2.3868 | -4.5252E-02 | -2.2734E-02 | 5.4489E-03 | 6.6341E-04 | 8.3633E-03 | 2.074E-03 | -3.7985E-03 |
| 6 | 17.1 | -1.0262E-02 | -4.9791E-02 | 8.1095E-03 | -3.1128E-03 | -7.4093E-03 | 1.8859E-03 | 1.09E-02 |
| 7 | 459.12 | -4.7806E-02 | 2.758E-02 | 1.7156E-02 | -1.1553E-02 | 3.4801E-03 | -4.3014E-03 | 1.7907E-03 |
| 8 | 22.874 | -1.054E-01 | 5.6177E-02 | -3.396E-03 | -3.0353E-03 | 1.5473E-04 | -1.2293E-04 | 1.7386E-04 |
| 9 | 2.9568 | -6.9104E-02 | 3.8495E-03 | -3.3338E-03 | 2.4235E-03 | -7.4057E-04 | 4.1293E-05 | 2.7562E-04 |
| 10 | -0.96878 | -3.3616E-02 | 1.2369E-02 | -4.2239E-03 | 3.8559E-04 | -4.0252E-05 | 8.4998E-06 | 1.6511E-07 |
| 11 | -0.59637 | 3.5059E-02 | 6.2863E-03 | -1.8551E-03 | 1.8951E-04 | -7.0416E-06 | 8.6416E-08 | -4.1185E-08 |
| 12 | -3.8236 | -2.9702E-02 | 5.3445E-03 | 8.4197E-05 | -5.5656E-05 | -5.2757E-06 | 1.3604E-06 | -7.3347E-08 |
| 13 | 3.7329 | -3.8006E-02 | 4.9052E-03 | -3.4422E-04 | -3.9169E-06 | -1.8064E-06 | 5.6096E-07 | -3.3736E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.898 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.38 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
