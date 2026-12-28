# Miniature camera lens, 7 elements, 4.75 mm, f/1.67

- lens: US10935760B2/embodiment-7
- source: US10935760B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 1.67
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.75 mm at f/1.67, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.539 | air | stop |
| 2 | 2.073 | 0.72 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.877 | 0.191 | air | asphere |
| 4 | -7.866 | 0.24 | 1.68 / 18.4 | element 2, asphere |
| 5 | -372.902 | 0.038 | air | asphere |
| 6 | 2.422 | 0.333 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.505 | 0.118 | air | asphere |
| 8 | 5.866 | 0.3 | 1.65 / 21.5 | element 4, asphere |
| 9 | 5.087 | 0.482 | air | asphere |
| 10 | 4.502 | 0.381 | 1.639 / 23.5 | element 5, asphere |
| 11 | 3.559 | 0.238 | air | asphere |
| 12 | 18.011 | 1.19 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.514 | 0.332 | air | asphere |
| 14 | -4.43 | 0.47 | 1.534 / 55.9 | element 7, asphere |
| 15 | 1.547 | 0.6 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.117 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.45411 | -1.1325E-02 | 1.266E-02 | -3.0089E-02 | 3.6435E-02 | -2.6803E-02 | 1.0649E-02 | -1.8152E-03 |
| 3 | 9.6634 | -3.5322E-02 | -9.9311E-03 | 8.2312E-04 | 7.6181E-03 | -3.1221E-03 | -9.3683E-04 | 4.5297E-04 |
| 4 | -14.18 | 1.6329E-02 | -7.4414E-02 | 9.1183E-02 | -4.7122E-02 | 9.3616E-03 | 0 | 0 |
| 5 | -1 | -4.4048E-03 | -7.3547E-02 | 1.1958E-01 | -8.0417E-02 | 2.3655E-02 | -1.9981E-03 | 0 |
| 6 | -17.097 | 4.3657E-02 | -1.7472E-01 | 1.4342E-01 | -1.0276E-01 | 5.7891E-02 | -1.88E-02 | 2.6353E-03 |
| 7 | -8.4023 | -6.2539E-02 | 3.5853E-02 | -1.6386E-01 | 1.9672E-01 | -1.0696E-01 | 2.7651E-02 | -2.7837E-03 |
| 8 | -48.146 | -1.8236E-02 | 4.2106E-02 | -5.0953E-02 | 4.389E-02 | -2.4959E-02 | 6.9008E-03 | -9.3143E-04 |
| 9 | -26.395 | 1.8417E-02 | 1.8647E-03 | 5.9536E-02 | -8.8239E-02 | 5.462E-02 | -1.7074E-02 | 2.2348E-03 |
| 10 | -3.7367 | -5.3905E-02 | -2.4911E-02 | 4.0593E-02 | -1.625E-02 | -2.2959E-03 | 3.1199E-03 | -5.9714E-04 |
| 11 | 1.1875 | -2.4839E-02 | -7.8176E-02 | 8.0186E-02 | -4.1508E-02 | 1.1543E-02 | -1.6099E-03 | 8.7295E-05 |
| 12 | -50 | 5.8368E-02 | -6.6423E-02 | 3.6037E-02 | -1.1289E-02 | 1.6624E-03 | -5.7543E-05 | -5.5443E-06 |
| 13 | -5.4958 | 1.9929E-02 | -1.7221E-02 | 5.8638E-03 | -8.5213E-04 | 1.6039E-05 | 8.8741E-06 | -7.3057E-07 |
| 14 | 0.73191 | 4.4612E-03 | -2.5931E-02 | 1.0194E-02 | -1.574E-03 | 1.1584E-04 | -3.7096E-06 | 3.0114E-08 |
| 15 | -8.9183 | -2.9543E-02 | 7.7656E-03 | -2.1265E-03 | 4.092E-04 | -4.9955E-05 | 3.2449E-06 | -8.3017E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.52 | mm | 0.0442 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.82 | mm | 0.0946 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.99 | mm | 0.104 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -69.45 | mm | 0.556 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -31.58 | mm | 0.253 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
