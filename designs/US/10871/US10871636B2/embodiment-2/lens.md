# Miniature camera lens, 6 elements, 3.396 mm, f/2

- lens: US10871636B2/embodiment-2
- source: US10871636B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.396
- f_number: 2
- half_field_deg: 40.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.396 mm at f/2, with a half field of
40.73 degrees.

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
- Half field: 40.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop in the patent, stop |
| 2 | 1.837 | 0.215 | 1.671 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.256 | 0.097 | air | 2 in the patent, asphere |
| 4 | 2.099 | 0.255 | 1.801 / 34.97 | 3 in the patent, element 2, asphere |
| 5 | 4.369 | 0.045 | air | 4 in the patent, asphere |
| 6 | 2.578 | 0.462 | 1.545 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -138.67 | 0.505 | air | 6 in the patent, asphere |
| 8 | -6.738 | 0.397 | 1.535 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.196 | 0.401 | air | 8 in the patent, asphere |
| 10 | -0.668 | 0.219 | 1.808 / 22.76 | 9 in the patent, element 5, asphere |
| 11 | -0.936 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.504 | 0.949 | 1.535 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.492 | 0.817 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.4954 | -1.5332E-01 | 1.806E-01 | -2.1E-01 | 1.4204E-01 | 8.0637E-02 | -1.1606E-01 | 1.8266E-02 |
| 3 | -2.6263 | -1.6135E-01 | 2.0331E-01 | -3.6327E-02 | -3.2664E-01 | 1.1556E-01 | 6.2924E-01 | -4.6286E-01 |
| 4 | 3.3031 | -1.3255E-01 | 1.8785E-01 | -2.2341E-01 | -7.4502E-02 | -1.1134E-02 | -1.2555E-01 | 2.4129E-01 |
| 5 | -120.28 | 1.3283E-01 | 4.0999E-02 | 9.5824E-02 | -2.7686E-01 | -2.7193E-01 | 3.1437E-01 | 1.207E-01 |
| 6 | 5.5826 | -8.3282E-02 | 2.4249E-01 | -3.2756E-01 | -5.5633E-02 | 1.1223E-01 | 1.0231E-01 | -1.9937E-01 |
| 7 | 0 | -9.292E-02 | -2.6047E-02 | -4.5329E-02 | -1.0538E-02 | 3.738E-03 | 8.4016E-02 | -1.2095E-01 |
| 8 | -30.75 | -1.2682E-01 | -5.0458E-02 | -3.3313E-02 | -2.269E-02 | 4.9192E-02 | 5.0959E-02 | -2.2659E-02 |
| 9 | 2.4506 | -6.7038E-02 | 1.0273E-02 | -1.9604E-02 | -1.6683E-02 | 2.9501E-02 | 3.0965E-02 | -1.1991E-02 |
| 10 | -3.1064 | -8.4112E-02 | -9.5331E-03 | -2.0915E-02 | 1.0548E-02 | 1.2964E-02 | -2.681E-04 | -7.1602E-03 |
| 11 | -2.9825 | -2.1614E-02 | -1.2648E-02 | 7.4155E-03 | 2.4645E-03 | 1.1107E-03 | 8.4395E-04 | -7.0657E-05 |
| 12 | -11.75 | -1.1638E-01 | 1.8144E-02 | 9.6839E-04 | 1.1979E-04 | -2.2866E-05 | -2.6954E-05 | 3.369E-06 |
| 13 | -4.5808 | -5.585E-02 | 1.2784E-02 | -2.1394E-03 | 1.506E-04 | 1.3043E-06 | -9.1766E-07 | 2.069E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.396 | mm | 0.0136 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.73 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
