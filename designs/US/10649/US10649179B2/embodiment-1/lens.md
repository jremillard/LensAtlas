# Wide-angle lens, 6 elements, 1.91 mm, f/2.38

- lens: US10649179B2/embodiment-1
- source: US10649179B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 2.38
- half_field_deg: 64.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.91 mm at f/2.38, with a half field of 64.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.623 | 0.28 | 1.545 / 56 | element 1, asphere |
| 2 | 2.208 | 0.471 | air | asphere |
| 3 | infinity | -0.093 | air |  |
| 4 | 1.074 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | 0.907 | 0.246 | air | asphere |
| 6 | infinity | 0.002 | air | stop |
| 7 | 4.978 | 0.448 | 1.544 / 56 | element 3, asphere |
| 8 | -2.361 | 0.005 | air | asphere |
| 9 | infinity | 0.104 | air |  |
| 10 | 1.888 | 0.513 | 1.544 / 56 | element 4, asphere |
| 11 | -1.858 | 0.431 | air | asphere |
| 12 | -0.688 | 0.27 | 1.669 / 19.5 | element 5, asphere |
| 13 | -1.292 | 0.03 | air | asphere |
| 14 | 1.293 | 0.91 | 1.544 / 56 | element 6, asphere |
| 15 | 1.428 | 0.35 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 4.6522E-01 | -5.0741E-01 | 3.828E-01 | -1.8927E-01 | 5.4102E-02 | -6.4451E-03 | 0 |
| 2 | -48.546 | 1.1387E+00 | -1.1767E+00 | 1.2389E+00 | -7.4276E-01 | 9.942E-02 | 3.0359E-02 | 0 |
| 4 | -0.29821 | -2.4394E-01 | 2.187E-01 | -2.681E+00 | 4.8506E+00 | -4.3633E+00 | 1.523E+00 | 0 |
| 5 | -2.2154 | 5.834E-02 | 2.761E-01 | -1.617E+00 | 2.6706E+00 | 9.6354E+00 | 0 | 0 |
| 7 | -1 | -1.8625E-01 | 2.9922E-04 | -3.922E-01 | 1.819E+00 | -4.5406E+00 | 0 | 0 |
| 8 | -7.0937 | -1.2218E+00 | 3.0948E+00 | -9.7931E+00 | 1.9493E+01 | -2.0518E+01 | 0 | 0 |
| 10 | -60.99 | -6.7874E-02 | -1.8766E+00 | 8.3722E+00 | -2.2107E+01 | 3.7683E+01 | -3.3549E+01 | 0 |
| 11 | -27.973 | -6.5358E-01 | 8.6458E-01 | -1.8613E+00 | 3.2712E+00 | -1.2743E+00 | -2.3014E+00 | 0 |
| 12 | -3.8536 | 4.5572E-01 | -3.1121E+00 | 9.1246E+00 | -1.2546E+01 | 8.5309E+00 | -2.4861E+00 | 0 |
| 13 | -4.2189 | 5.9751E-01 | -1.7526E+00 | 3.4447E+00 | -3.5792E+00 | 1.9905E+00 | -5.6417E-01 | 6.3808E-02 |
| 14 | -10.946 | -1.3977E-01 | 1.1546E-01 | -1.1734E-01 | 9.1784E-02 | -3.9262E-02 | 8.1662E-03 | -6.8025E-04 |
| 15 | -13.814 | -5.0854E-02 | 3.866E-02 | -4.0656E-02 | 2.3122E-02 | -7.4847E-03 | 1.3352E-03 | -1.0438E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.29 | mm | 0.21 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.45 | mm | 0.0596 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
