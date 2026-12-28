# Miniature camera lens, 6 elements, 4.3 mm, f/1.95

- lens: US9977222B2/embodiment-10
- source: US9977222B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 1.95
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.3 mm at f/1.95, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.343 | air | stop |
| 2 | 1.624 | 0.661 | 1.544 / 56 | element 1, asphere |
| 3 | -83.186 | 0.053 | air | asphere |
| 4 | 15.401 | 0.23 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.522 | 0.305 | air | asphere |
| 6 | infinity | 0.007 | air |  |
| 7 | 7.548 | 0.457 | 1.544 / 56 | element 3, asphere |
| 8 | -40.393 | 0.265 | air | asphere |
| 9 | -5.052 | 0.414 | 1.66 / 20.4 | element 4, asphere |
| 10 | -6.134 | 0.235 | air | asphere |
| 11 | 2.99 | 0.34 | 1.544 / 56 | element 5, asphere |
| 12 | 2.764 | 0.323 | air | asphere |
| 13 | 2.717 | 0.681 | 1.544 / 56 | element 6, asphere |
| 14 | 1.693 | 0.524 | air | asphere |
| 15 | infinity | 0.22 | 1.517 / 64.2 |  |
| 16 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.46583 | 8.5233E-03 | -2.295E-03 | 4.1493E-02 | -1.1495E-01 | 1.1618E-01 | -4.9259E-02 | 0 |
| 3 | -1 | -1.4856E-01 | 5.1981E-01 | -9.5366E-01 | 9.7608E-01 | -5.55E-01 | 1.2721E-01 | 0 |
| 4 | -90 | -2.628E-01 | 9.4527E-01 | -1.8143E+00 | 2.1123E+00 | -1.3356E+00 | 3.4672E-01 | 0 |
| 5 | -2.3592 | -1.4985E-01 | 5.1956E-01 | -9.3157E-01 | 1.0582E+00 | -5.3906E-01 | 9.0869E-02 | 0 |
| 7 | -1 | -9.8082E-02 | 4.5968E-03 | 7.6452E-02 | -3.2595E-01 | 5.3929E-01 | -2.3598E-01 | 0 |
| 8 | 0 | -8.9292E-02 | 3.2295E-02 | -1.0241E-01 | 9.5789E-02 | -2.306E-02 | 6.868E-02 | -3.7622E-02 |
| 9 | 6.1213 | -5.4533E-02 | 2.3744E-02 | -3.3179E-02 | -3.401E-02 | 1.017E-01 | -4.5073E-02 | 0 |
| 10 | -6.664 | -3.2569E-02 | -9.0012E-02 | 1.7899E-01 | -1.6933E-01 | 1.0358E-01 | -3.5257E-02 | 4.684E-03 |
| 11 | 1.4688 | 4.1527E-02 | -2.383E-01 | 2.1163E-01 | -1.2947E-01 | 5.1071E-02 | -1.1495E-02 | 1.1172E-03 |
| 12 | -1.929 | 3.4671E-02 | -1.0344E-01 | 6.5663E-02 | -2.262E-02 | 4.6365E-03 | -5.4963E-04 | 2.9446E-05 |
| 13 | -1.8191 | -2.4032E-01 | 1.0316E-01 | -1.1881E-02 | -3.8765E-03 | 1.388E-03 | -1.5922E-04 | 6.3369E-06 |
| 14 | -0.82945 | -2.2769E-01 | 1.0577E-01 | -4.1114E-02 | 1.1224E-02 | -1.9791E-03 | 1.9668E-04 | -8.17E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.73 | mm | 0.0938 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -51.2 | mm | 0.41 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -143.41 | mm | 1.15 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.78 | mm | 0.0862 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
