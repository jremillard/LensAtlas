# Miniature camera lens, 7 elements, 3.879 mm, f/2.15

- lens: US10444472B2/embodiment-1
- source: US10444472B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.879
- f_number: 2.15
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.879 mm at f/2.15, with a half field of
37.4 degrees.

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
- Half field: 37.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.664 | 0.24 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.49 | 0.1 | air | 2 in the patent, asphere |
| 4 | 1.932 | 0.558 | 1.854 / 40.38 | 3 in the patent, element 2, asphere |
| 5 | 10.844 | 0.05 | air | 4 in the patent, asphere |
| 6 | 9.308 | 0.5 | 1.5346 / 56.07 | 5 in the patent, element 3, asphere |
| 7 | -26.415 | 0.66 | air | 6 in the patent, asphere |
| 8 | 12.006 | 0.329 | 1.6509 / 21.52 | 7 in the patent, element 4, asphere |
| 9 | 3.704 | 0.149 | air | 8 in the patent, asphere |
| 10 | -6.285 | 0.829 | 1.713 / 53.94 | 9 in the patent, element 5, asphere |
| 11 | -1.288 | 0.03 | air | 10 in the patent, asphere |
| 12 | -27.277 | 0.304 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 10.574 | 0.03 | air | 12 in the patent, asphere |
| 14 | 3.743 | 0.295 | 1.5352 / 56.09 | 13 in the patent, element 7, asphere |
| 15 | 1.051 | 0.669 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -16.247 | -6.8063E-02 | 2.8977E-02 | -6.4648E-03 | -2.1394E-02 | 3.427E-02 | -2.2842E-02 | 6.233E-03 |
| 3 | -6.9869 | -4.0426E-02 | -1.6242E-02 | 2.1313E-02 | -3.4788E-03 | -1.0087E-02 | 1.0294E-02 | -3.7188E-03 |
| 4 | -0.90403 | -5.1129E-02 | 3.2677E-02 | -1.9131E-02 | -1.0048E-03 | 3.8194E-03 | -2.6326E-03 | -2.4091E-04 |
| 5 | 0 | -1.8986E-02 | 9.2961E-03 | -8.4464E-03 | 1.8878E-03 | -5.0921E-03 | 8.8164E-04 | 3.43E-04 |
| 6 | 0 | -1.1124E-02 | 9.9884E-03 | -1.2106E-03 | 3.8284E-03 | 8.2799E-05 | 1.0367E-04 | 0 |
| 7 | 0 | -2.2014E-03 | 3.3406E-04 | 1.1526E-04 | 1.2968E-03 | 0 | 0 | 0 |
| 8 | 0 | -1.4504E-01 | 3.4701E-02 | -3.2589E-02 | 7.7084E-03 | 1.4189E-03 | -1.3186E-03 | -6.7335E-04 |
| 9 | -41.038 | -7.4198E-02 | 1.0266E-02 | 1.7357E-03 | 3.5834E-04 | 4.5333E-04 | 2.7444E-05 | -5.0209E-05 |
| 10 | -0.93028 | -2.2955E-02 | 3.0235E-02 | -4.7577E-03 | 4.175E-04 | -1.289E-04 | 2.9706E-05 | -4.1035E-06 |
| 11 | -5.7642 | -5.0759E-02 | 3.1302E-02 | -2.1556E-03 | -3.0353E-04 | 1.7652E-05 | -6.7226E-07 | 1.4361E-06 |
| 12 | 0 | -3.1321E-02 | 6.8513E-03 | -1.7931E-04 | -6.9576E-05 | -1.4043E-05 | -6.3021E-06 | 1.7997E-08 |
| 13 | 0.22675 | -1.0631E-02 | -2.2961E-03 | 2.2979E-04 | -7.9558E-06 | -6.0434E-06 | -3.8684E-07 | -9.4887E-08 |
| 14 | -8.9773 | -2.4988E-02 | 4.8359E-04 | 2.2532E-04 | 2.1595E-05 | -2.0821E-07 | -3.6327E-07 | -5.3835E-09 |
| 15 | -5.7941 | -3.1986E-02 | 4.7533E-03 | -3.3178E-04 | -1.6886E-06 | 1.7942E-06 | -7.6077E-08 | -4.3587E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.879 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.436 | mm | 0.0435 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.663 | mm | 0.0213 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.895 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.29 | mm | 0.0663 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.118 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.151 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.83 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.395 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -5.48714), `f_element4` (calculated -8.3601): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
