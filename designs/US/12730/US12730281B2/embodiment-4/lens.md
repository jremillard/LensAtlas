# Camera lens, 4 elements, 14.58 mm, f/2.73

- lens: US12730281B2/embodiment-4
- source: US12730281B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.58
- f_number: 2.73
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 14.58 mm at f/2.73, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.524 | air | stop |
| 2 | 5.9392 | 1.321 | 1.562 / 44.6 | element 1, asphere |
| 3 | -3.7233 | 0.1 | air | asphere |
| 4 | -13.5 | 0.35 | 1.614 / 25.6 | element 2, asphere |
| 5 | -6.4118 | 0.162 | air | asphere |
| 6 | 11.4981 | 0.3 | 1.587 / 28.3 | element 3, asphere |
| 7 | 1.5453 | 0.738 | air | asphere |
| 8 | -13.1944 | 0.429 | 1.534 / 56 | element 4, asphere |
| 9 | -5.7612 | 0.032 | air | asphere |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | 14.3 | 1.545 / 56.1 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.822 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.16635 | -7.8439835E-05 | 4.0093442E-04 | -2.8408411E-04 | -1.3562097E-05 | 5.5562622E-05 | -1.9500452E-05 | 3.1808648E-06 |
| 3 | -4.37777 | 6.1659652E-02 | -5.4445194E-02 | 3.0327914E-02 | -1.1018514E-02 | 2.6671572E-03 | -4.2902703E-04 | 4.4221926E-05 |
| 4 | -67.623 | 7.726921E-02 | -5.4008061E-02 | 7.445473E-03 | 2.1808494E-02 | -1.9356972E-02 | 8.449732E-03 | -2.3004409E-03 |
| 5 | 0 | 7.4210135E-02 | -5.7527305E-02 | 3.8892116E-02 | -5.3607132E-03 | -7.2899565E-03 | 5.1946365E-03 | -1.7718681E-03 |
| 6 | 0 | -1.0959523E-01 | 1.0103273E-01 | -2.6890133E-02 | -1.4702365E-02 | 1.6295537E-02 | -7.3703391E-03 | 2.0664686E-03 |
| 7 | -4.71611 | -8.832714E-02 | 1.1854496E-01 | -7.0114804E-02 | 1.7047232E-02 | 1.972274E-03 | -2.5084734E-03 | 7.1312642E-04 |
| 8 | 0 | -3.2282416E-03 | -1.2515571E-02 | 3.0817044E-02 | -2.5113477E-02 | 1.1282171E-02 | -3.1085481E-03 | 5.3277656E-04 |
| 9 | -17.1816 | -6.6906822E-03 | -5.0792911E-03 | 1.4875648E-02 | -1.1349022E-02 | 4.7295189E-03 | -1.1452077E-03 | 1.6089399E-04 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | -2.5935323E-07 | 8.611645E-09 | 0 | 0 |
| 3 | -2.650002E-06 | 7.0394021E-08 | 0 | 0 |
| 4 | 4.0859901E-04 | -4.6129474E-05 | 3.0048754E-06 | -8.5890545E-08 |
| 5 | 3.6562715E-04 | -4.6262905E-05 | 3.3005208E-06 | -1.0142497E-07 |
| 6 | -3.8574174E-04 | 4.7022769E-05 | -3.3974781E-06 | 1.1036734E-07 |
| 7 | -9.3283166E-05 | 4.7800221E-06 | 0 | 0 |
| 8 | -5.1916108E-05 | 2.1472389E-06 | 0 | 0 |
| 9 | -1.1929893E-05 | 3.3161866E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.58 | mm | 0.0583 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.28 | mm | 0.0342 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.53 | mm | 0.156 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.76 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
