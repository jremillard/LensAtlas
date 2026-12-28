# Miniature camera lens, 6 elements, 3.46 mm, f/2.09

- lens: US11156803B2/embodiment-10
- source: US11156803B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.46
- f_number: 2.09
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.46 mm at f/2.09, with a half field of 42.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.306 | air | stop |
| 2 | 1.253 | 0.478 | 1.534 / 55.9 | element 1, asphere |
| 3 | 4.028 | 0.048 | air | asphere |
| 4 | 5.165 | 0.226 | 1.669 / 19.4 | element 2, asphere |
| 5 | 2.804 | 0.191 | air | asphere |
| 6 | infinity | 0.064 | air |  |
| 7 | 8.094 | 0.294 | 1.534 / 55.9 | element 3, asphere |
| 8 | 11.801 | 0.18 | air | asphere |
| 9 | -20.561 | 0.266 | 1.566 / 37.4 | element 4, asphere |
| 10 | -200 | 0.287 | air | asphere |
| 11 | 2.631 | 0.421 | 1.544 / 56 | element 5, asphere |
| 12 | -13.592 | 0.606 | air | asphere |
| 13 | -2.458 | 0.401 | 1.534 / 55.9 | element 6, asphere |
| 14 | 2.968 | 0.12 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.42463 | -2.631E-02 | -4.0908E-02 | 2.1525E-01 | -9.1692E-01 | 1.4819E+00 | -9.698E-01 | 0 |
| 3 | -10.092 | -2.8506E-01 | 5.5406E-01 | -3.8216E-01 | 8.4848E-02 | -2.0002E-01 | 0 | 0 |
| 4 | -99 | -2.4297E-01 | 6.2894E-01 | 5.9636E-02 | -1.4904E+00 | 1.9609E+00 | -9.6488E-01 | 0 |
| 5 | -10.083 | -4.9856E-02 | 5.076E-01 | -2.0302E-01 | -5.7692E-01 | 1.0266E+00 | 0 | 0 |
| 7 | 48.504 | -2.378E-01 | 3.5219E-01 | -2.452E+00 | 8.0226E+00 | -1.3603E+01 | 9.0793E+00 | 0 |
| 8 | 70.731 | -1.6532E-01 | -5.5721E-01 | 4.1902E+00 | -1.7101E+01 | 3.8077E+01 | -4.8282E+01 | 3.2014E+01 |
| 9 | -36.733 | -3.3855E-01 | 6.9597E-01 | -1.9851E+00 | 4.8599E+00 | -8.2212E+00 | 7.9856E+00 | -3.8788E+00 |
| 10 | -6.7133 | -3.9458E-01 | 3.0789E-01 | 2.8518E-01 | -1.2664E+00 | 1.8988E+00 | -1.4204E+00 | 5.2592E-01 |
| 11 | -20.435 | -6.445E-02 | -1.6139E-01 | 3.0568E-01 | -2.913E-01 | 8.4509E-02 | 4.7859E-02 | -4.029E-02 |
| 12 | 18.796 | 1.2797E-02 | -1.6657E-01 | 3.2934E-01 | -3.658E-01 | 2.3242E-01 | -8.5976E-02 | 1.8242E-02 |
| 13 | -2.1274 | -3.5347E-01 | 3.7975E-01 | -2.3251E-01 | 1.0312E-01 | -3.2553E-02 | 6.9054E-03 | -9.2251E-04 |
| 14 | -32.364 | -1.987E-01 | 1.7923E-01 | -1.0727E-01 | 4.1125E-02 | -1.0082E-02 | 1.5278E-03 | -1.3325E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -8.2481E+00 | 0 |
| 9 | 7.097E-01 | 0 |
| 10 | -7.9426E-02 | 1.1303E-03 |
| 11 | 1.0339E-02 | -9.3205E-04 |
| 12 | -2.0412E-03 | 9.2185E-05 |
| 13 | 6.9773E-05 | -2.2744E-06 |
| 14 | 5.7544E-06 | -8.0588E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.53 | mm | 0.0762 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 46.97 | mm | 0.376 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -40.51 | mm | 0.324 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
