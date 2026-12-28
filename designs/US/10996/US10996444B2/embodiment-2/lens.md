# Wide-angle lens, 8 elements, 1.34 mm, f/2.4

- lens: US10996444B2/embodiment-2
- source: US10996444B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: 2.4
- half_field_deg: 77.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 8 elements and 14 aspheric surfaces. The
focal length is 1.34 mm at f/2.4, with a half field of 77.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.566 | 1.354 | 1.603 / 60.7 | element 1, asphere |
| 2 | 4.815 | 1.58 | air | asphere |
| 3 | 43.246 | 0.663 | 1.544 / 56 | element 2, asphere |
| 4 | 1.324 | 1.249 | air | asphere |
| 5 | -2.504 | 0.6 | 1.669 / 19.5 | element 3, asphere |
| 6 | 10.391 | 0.259 | air | asphere |
| 7 | 1.852 | 0.916 | 1.614 / 26 | element 4, asphere |
| 8 | -5.708 | 0.14 | air | asphere |
| 9 | infinity | 0.12 | air | stop |
| 10 | 1.984 | 0.615 | 1.669 / 19.5 | element 5, asphere |
| 11 | 1.568 | 0.066 | air | asphere |
| 12 | 1.843 | 1.412 | 1.534 / 55.9 | element 6, asphere |
| 13 | -0.67 | 0.02 | 1.55 / 43.9 | element 7, asphere |
| 14 | -0.693 | 0.556 | 1.639 / 23.5 | element 8, asphere |
| 15 | -2.113 | 0.724 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.35 | 1.517 / 64.2 |  |
| 19 | infinity | 0.968 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.2108 | 4.109E-04 | -3.6809E-05 | 1.3639E-06 | -1.3635E-08 | -1.177E-10 | -1.6687E-14 |
| 2 | -0.75862 | -1.0023E-04 | -4.0647E-05 | -1.8055E-06 | 7.4153E-08 | 4.42E-12 | 1.5202E-12 |
| 3 | 88.801 | -4.699E-03 | 4.2953E-04 | 1.5655E-04 | -3.2292E-05 | 2.5589E-06 | -8.1057E-08 |
| 4 | -0.17516 | -4.8176E-02 | -1.344E-02 | -1.1023E-02 | 1.4443E-02 | -1.0822E-02 | 2.9562E-03 |
| 5 | -14.551 | -2.4352E-01 | 1.2062E-01 | 6.8572E-02 | -1.3335E-01 | 8.0517E-02 | -1.9458E-02 |
| 6 | 89.766 | -1.9792E-01 | 2.0321E-01 | -7.364E-02 | -2.0599E-02 | 1.2561E-02 | 0 |
| 7 | -1.1602 | -1.2022E-01 | 1.1214E-01 | -4.6098E-02 | -2.212E-02 | 2.0761E-02 | 0 |
| 8 | 33.751 | -1.0856E-01 | 2.0715E-01 | -2.0147E-01 | 1.4749E-01 | -2.1974E-02 | 0 |
| 10 | -1.6149 | -1.3474E-01 | 1.99E-01 | -7.2687E-02 | -3.0562E-02 | 3.5852E-02 | 0 |
| 11 | -0.80881 | -2.1647E-01 | 4.6359E-01 | -9.8581E-01 | 2.1931E+00 | -2.5037E+00 | 1.0681E+00 |
| 12 | -12.212 | 4.6813E-02 | 3.4845E-02 | -3.7264E-01 | 1.298E+00 | -1.57E+00 | 6.3433E-01 |
| 13 | -0.82198 | 2.2477E+00 | -2.4951E+01 | 9.7016E+01 | -1.7866E+02 | 1.5512E+02 | -5.1266E+01 |
| 14 | -0.58201 | -4.632E-01 | 4.1988E+00 | -1.6785E+01 | 3.1011E+01 | -2.674E+01 | 8.5365E+00 |
| 15 | 0.0064874 | 3.5635E-02 | -3.4681E-02 | 5.5288E-02 | -4.5793E-02 | 1.8103E-02 | -2.8133E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.79 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.96 | mm | 0.0237 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -27.4 | mm | 0.219 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
