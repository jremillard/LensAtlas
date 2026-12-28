# Miniature camera lens, 4 elements, 4.19 mm, f/2.8

- lens: US8358475B2/embodiment-3
- source: US8358475B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.19 mm at f/2.8, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.02275 | 0.572 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.6029 | 0.05 | air | asphere |
| 4 | 2.77666 | 0.25 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.4806 | 1.057 | air | asphere |
| 6 | -0.90105 | 0.338 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.98407 | 0.05 | air | asphere |
| 8 | 1.55736 | 0.696 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.36541 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.738 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.47712 | -1.49048E-02 | -3.20996E-02 | 1.36434E-01 | -5.1064E-01 | 5.44939E-01 | -4.20719E-02 | -2.26134E-01 |
| 3 | 9.38163 | -5.67165E-01 | 1.81429E-01 | 3.07315E-01 | -2.13971E-01 | 4.01318E-03 | -3.26507E-01 | 2.5861E-01 |
| 4 | 5.69226 | -5.88645E-01 | -3.27211E-02 | 1.012E+00 | -6.34371E-01 | -1.63857E-01 | -3.33703E-01 | 4.66632E-01 |
| 5 | -1 | -7.14341E-02 | -1.2343E-01 | 5.56557E-01 | -6.16812E-01 | 2.50333E-01 | -1.35918E-01 | 9.60285E-02 |
| 6 | -6.45318 | -4.5313E-01 | 5.54257E-01 | -5.5794E-01 | 3.86017E-01 | -9.59618E-02 | 7.63474E-04 | -2.01763E-02 |
| 7 | -0.770413 | -1.40595E-02 | 1.2231E-01 | -1.38231E-01 | 1.22297E-01 | 3.01829E-03 | -3.98952E-02 | 1.16151E-02 |
| 8 | -15.4699 | -5.98206E-02 | 2.8257E-02 | -1.0373E-02 | 1.0926E-03 | 2.11143E-04 | -3.50931E-05 | -4.70123E-07 |
| 9 | -7.49092 | -6.42043E-02 | 2.3909E-02 | -7.23526E-03 | 9.42809E-04 | 7.46338E-07 | -1.43131E-05 | 1.05971E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.52 | mm | 0.0602 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.76 | mm | 0.102 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 45.15 | mm | 0.361 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 73.3 | mm | 0.586 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
