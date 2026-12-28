# Miniature camera lens, 7 elements, 4.215 mm, f/1.55

- lens: US10996435B2/embodiment-2
- source: US10996435B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.215
- f_number: 1.55
- half_field_deg: 39.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.215 mm at f/1.55, with a half
field of 39.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2446 | 0.5553 | 1.546 / 56.11 | element 1, asphere |
| 2 | 18.3608 | 0.0234 | air | asphere |
| 3 | 11.4867 | 0.4404 | 1.546 / 56.11 | element 2, asphere |
| 4 | -11.4458 | 0.02 | air | asphere |
| 5 | infinity | 0.02 | air | stop in the patent, stop |
| 6 | 3.8702 | 0.24 | 1.666 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 1.9354 | 0.3989 | air | 6 in the patent, asphere |
| 8 | 12.1348 | 0.4949 | 1.532 / 51.65 | 7 in the patent, element 4, asphere |
| 9 | -15.0024 | 0.4505 | air | 8 in the patent, asphere |
| 10 | -4.1451 | 0.5589 | 1.583 / 42.58 | 9 in the patent, element 5, asphere |
| 11 | -1.8276 | 0.02 | air | 10 in the patent, asphere |
| 12 | 18.8668 | 0.4686 | 1.666 / 20.37 | 11 in the patent, element 6, asphere |
| 13 | -27.6644 | 0.2105 | air | 12 in the patent, asphere |
| 14 | -3.4925 | 0.36 | 1.546 / 56.11 | 13 in the patent, element 7, asphere |
| 15 | 2.6003 | 0.7662 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.516 / 56.11 | 15 in the patent |
| 17 | infinity | 0.0513 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.201 | -3.2744E-02 | 5.2795E-03 | -4.0845E-02 | 2.3395E-02 | -3.7972E-03 | 0 | 0 |
| 2 | -12.3568 | -1.0276E-01 | 8.093E-02 | -4.114E-02 | 1.1343E-02 | -9.2288E-04 | 0 | 0 |
| 3 | 1.6985 | -3.0318E-02 | 8.5611E-02 | -4.5254E-02 | 2.5016E-02 | -1.3134E-02 | 6.8995E-04 | 7.1454E-04 |
| 4 | 15.0379 | 1.7198E-01 | -3.0749E-01 | 3.7568E-01 | -3.5768E-01 | 2.14E-01 | -6.966E-02 | 9.3903E-03 |
| 6 | -0.3894 | 5.1565E-03 | -1.3411E-01 | 1.9716E-01 | -1.7668E-01 | 1.0342E-01 | -2.9897E-02 | 3.0968E-03 |
| 7 | 1.2054 | -1.5515E-01 | 1.7176E-01 | -3.0974E-01 | 4.3068E-01 | -3.6927E-01 | 1.7425E-01 | -3.4166E-02 |
| 8 | 15.5483 | -3.9879E-02 | -5.419E-04 | -5.3243E-02 | 9.157E-02 | -9.3519E-02 | 4.1796E-02 | -6.3416E-03 |
| 9 | -48.6026 | -2.8816E-02 | -4.4221E-02 | 7.3521E-02 | -1.3197E-01 | 1.1686E-01 | -5.4277E-02 | 1.0384E-02 |
| 10 | 0 | 4.4885E-03 | -2.2993E-02 | 2.1724E-03 | -7.9266E-04 | -5.1539E-04 | 1.2674E-04 | 7.7229E-05 |
| 11 | -0.1751 | 6.1058E-03 | 4.443E-02 | -7.2505E-02 | 6.4463E-02 | -2.6071E-02 | 4.9226E-03 | -3.5114E-04 |
| 12 | -18.0548 | -5.6433E-02 | 1.019E-02 | -7.9295E-02 | 8.3119E-02 | -3.7696E-02 | 8.0404E-03 | -6.5164E-04 |
| 13 | 50.6941 | 5.9374E-02 | -9.221E-02 | 3.1418E-02 | -8.762E-04 | -2.202E-03 | 5.4416E-04 | -4.0327E-05 |
| 14 | -0.8537 | 2.9031E-03 | -9.1316E-03 | 5.1819E-03 | -9.9623E-04 | 8.6355E-05 | -2.8932E-06 | 0 |
| 15 | -3.8107 | -1.1045E-01 | 5.2874E-02 | -1.6298E-02 | 3.1585E-03 | -3.77E-04 | 2.5025E-05 | -6.9702E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.215 | mm | 0.0169 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.628 | mm | 0.037 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.573 | mm | 0.0846 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.112 | mm | 0.0489 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.657 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.129 | mm | 0.041 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.899 | mm | 0.135 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.674 | mm | 0.0214 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.74 deg | 3.582 | mm | 0.0716 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
