# Miniature camera lens, 6 elements, 4.37 mm, f/1.95

- lens: US11156803B2/embodiment-3
- source: US11156803B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.37
- f_number: 1.95
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.37 mm at f/1.95, with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.398 | air | stop |
| 2 | 1.813 | 0.799 | 1.545 / 56.1 | element 1, asphere |
| 3 | -139.238 | 0.035 | air | asphere |
| 4 | -87.051 | 0.18 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.996 | 0.301 | air | asphere |
| 6 | infinity | 0.143 | air |  |
| 7 | -200 | 0.413 | 1.566 / 37.4 | element 3, asphere |
| 8 | 7.745 | 0.087 | air | asphere |
| 9 | 1.89 | 0.22 | 1.566 / 37.4 | element 4, asphere |
| 10 | 2.571 | 0.54 | air | asphere |
| 11 | 4.398 | 0.524 | 1.544 / 56 | element 5, asphere |
| 12 | -8.087 | 1.024 | air | asphere |
| 13 | -2.395 | 0.396 | 1.544 / 56 | element 6, asphere |
| 14 | 5.086 | 0.2 | air | asphere |
| 15 | infinity | 0.08 | 1.517 / 64.2 |  |
| 16 | infinity | 0.261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.2978 | 4.3721E-02 | 1.4798E-02 | -2.7612E-02 | 2.2592E-02 | -6.6323E-03 | -7.7722E-04 | 0 |
| 3 | -90 | -6.5599E-03 | -1.3868E-03 | 4.4504E-02 | -3.6649E-02 | -1.086E-02 | 9.4851E-03 | 0 |
| 4 | -49.875 | 4.9958E-03 | 4.8646E-02 | -5.6024E-02 | 9.4239E-02 | -9.6415E-02 | 3.2027E-02 | 0 |
| 5 | 4.9374 | 3.0207E-02 | -2.101E-02 | 1.0337E-01 | -1.3588E-01 | 9.213E-02 | -2.3896E-02 | 0 |
| 7 | -90 | -1.1787E-02 | -8.2239E-02 | 9.1748E-02 | -8.1189E-02 | 3.6726E-02 | -4.999E-03 | 0 |
| 8 | 0 | -2.1989E-01 | 3.3978E-01 | -4.4244E-01 | 2.6897E-01 | -5.7805E-02 | -1.3219E-02 | 6.2351E-03 |
| 9 | 0.50501 | -4.0983E-01 | 5.173E-01 | -4.513E-01 | 1.8629E-01 | -9.7951E-03 | -2.9645E-02 | 1.444E-02 |
| 10 | -4.6588 | -2.0278E-01 | 1.5731E-01 | 4.7583E-02 | -1.861E-01 | 1.4516E-01 | -5.4759E-02 | 1.0375E-02 |
| 11 | -1.9552 | -2.3522E-02 | -3.0089E-02 | 3.5741E-02 | -2.5405E-02 | 1.2163E-02 | -4.0927E-03 | 8.8298E-04 |
| 12 | -33.225 | 2.206E-02 | -2.4948E-02 | 1.0674E-02 | 2.0189E-03 | -3.748E-03 | 1.4855E-03 | -2.8583E-04 |
| 13 | -0.8592 | -7.6264E-02 | 2.959E-02 | 1.2419E-03 | -2.5763E-03 | 6.7977E-04 | -9.4127E-05 | 7.633E-06 |
| 14 | -76.687 | -4.4965E-02 | 1.0178E-02 | -1.1217E-03 | 1.3585E-04 | -6.4012E-05 | 1.5298E-05 | -1.7026E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -2.4477E-03 | 0 |
| 10 | -7.9082E-04 | 0 |
| 11 | -1.0432E-04 | 5.0304E-06 |
| 12 | 2.7811E-05 | -1.0972E-06 |
| 13 | -3.4413E-07 | 6.6835E-09 |
| 14 | 9.1637E-08 | -1.9521E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.98 | mm | 0.0478 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.16 | mm | 0.105 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.3 | mm | 0.0904 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.31 | mm | 0.0425 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
