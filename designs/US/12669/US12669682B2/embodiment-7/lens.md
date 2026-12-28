# Camera lens, 6 elements, 11.95 mm, f/1.86

- lens: US12669682B2/embodiment-7
- source: US12669682B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.95
- f_number: 1.86
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 11.95 mm at f/1.86, with a half field of 23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.189 | air | stop |
| 2 | 4.2786 | 2.123 | 1.609 / 56.7 | element 1, asphere |
| 3 | -6.1167 | 0.05 | air | asphere |
| 4 | -47.619 | 0.397 | 1.566 / 37.4 | element 2, asphere |
| 5 | 3.0232 | 0.634 | air | asphere |
| 6 | 28.4188 | 0.406 | 1.562 / 44.6 | element 3, asphere |
| 7 | 15.6769 | 0.613 | air | asphere |
| 8 | 32.5492 | 0.774 | 1.587 / 28.3 | element 4, asphere |
| 9 | -11.7951 | -0.4 | air | asphere |
| 10 | infinity | 0.872 | air |  |
| 11 | -1.8488 | 0.32 | 1.66 / 20.4 | element 5, asphere |
| 12 | -2.6604 | 0.456 | air | asphere |
| 13 | 3.879 | 0.76 | 1.566 / 37.4 | element 6, asphere |
| 14 | 6.0318 | 5.154 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.256381 | -1.74117784E-04 | 7.85585003E-05 | -4.95733919E-05 | 7.86221213E-06 | 4.55450953E-08 | -2.35886247E-07 | 3.64246425E-08 |
| 3 | -48.0332 | -6.8982495E-03 | 3.78668175E-03 | -7.83703623E-04 | 6.16184346E-05 | 4.91736527E-06 | -1.65593756E-06 | 1.67346237E-07 |
| 4 | -99 | -1.52966348E-02 | 9.82451649E-04 | 4.65678276E-03 | -3.07369353E-03 | 1.10452474E-03 | -2.69091181E-04 | 4.70126029E-05 |
| 5 | -0.0584478 | -3.66810804E-02 | 6.14006631E-03 | -7.46907382E-04 | -1.57041879E-04 | 1.44060529E-04 | -7.8574336E-05 | 2.54460861E-05 |
| 6 | 85.9057 | 1.11362165E-02 | -1.58736657E-02 | 5.50138072E-03 | -1.47143692E-03 | 8.39167843E-04 | -4.44784728E-04 | 1.412839E-04 |
| 7 | 17.8303 | -8.10540915E-04 | -1.15500146E-02 | 3.38695551E-03 | 6.16148038E-04 | -5.17955441E-04 | 1.22961658E-04 | -1.39929353E-05 |
| 8 | 98.6735 | -1.56101191E-02 | -1.59624081E-03 | -3.44622917E-03 | 3.56098196E-03 | -1.39292259E-03 | 2.87581485E-04 | -3.33982936E-05 |
| 9 | -99 | -4.48157491E-03 | -1.55553096E-02 | 2.3704845E-02 | -2.75834818E-02 | 2.05129536E-02 | -9.70450982E-03 | 2.98600296E-03 |
| 11 | -1.10653 | 7.31686641E-02 | -8.28689299E-02 | 1.10069556E-01 | -1.14375776E-01 | 8.30806293E-02 | -4.14160683E-02 | 1.4243845E-02 |
| 12 | -0.90994 | 2.45912783E-02 | -3.62192302E-02 | 5.66318737E-02 | -5.66616069E-02 | 3.80209327E-02 | -1.73647561E-02 | 5.46227938E-03 |
| 13 | 0.0145 | -5.8304103E-02 | 1.47290855E-02 | -2.67463836E-03 | -4.15127995E-04 | 5.37560296E-04 | -2.12335953E-04 | 5.05424992E-05 |
| 14 | 0.410006 | -2.66362394E-02 | 1.42022133E-03 | 1.60813633E-03 | -1.07816105E-03 | 3.89194058E-04 | -9.33313509E-05 | 1.55080676E-05 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | -2.3816924E-09 | 5.76350369E-11 | 0 | 0 | 0 |
| 3 | -8.11944197E-09 | 1.59859569E-10 | 0 | 0 | 0 |
| 4 | -5.92181061E-06 | 5.24871269E-07 | -3.09696743E-08 | 1.08808601E-09 | -1.71623497E-11 |
| 5 | -4.74305939E-06 | 5.10042728E-07 | -2.97463522E-08 | 7.34248934E-10 | 0 |
| 6 | -2.69786652E-05 | 3.09168489E-06 | -1.97402197E-07 | 5.4216654E-09 | 0 |
| 7 | 5.82448604E-07 | 1.66571481E-08 | -1.32002173E-09 | 0 | 0 |
| 8 | 2.09434978E-06 | -5.62569232E-08 | 0 | 0 | 0 |
| 9 | -5.96950351E-04 | 7.48244514E-05 | -5.34148977E-06 | 1.65646531E-07 | 0 |
| 11 | -3.37587966E-03 | 5.41702563E-04 | -5.62498765E-05 | 3.41493602E-06 | -9.21839367E-08 |
| 12 | -1.18326796E-03 | 1.73384434E-04 | -1.64163763E-05 | 9.06707483E-07 | -2.21938205E-08 |
| 13 | -7.94753036E-06 | 8.31935886E-07 | -5.58668076E-08 | 2.17951979E-09 | -3.75606641E-11 |
| 14 | -1.79021881E-06 | 1.40422552E-07 | -7.10007772E-09 | 2.07009587E-10 | -2.61038091E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.95 | mm | 0.0478 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.01 | mm | 0.0401 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -62.96 | mm | 0.504 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.84 | mm | 0.119 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.89 | mm | 0.0871 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.03 | mm | 0.136 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
