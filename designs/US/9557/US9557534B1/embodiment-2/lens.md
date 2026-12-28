# Wide-angle lens, 6 elements, 3.62 mm, f/2.45

- lens: US9557534B1/embodiment-2
- source: US9557534B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.45
- half_field_deg: 56.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.62 mm at f/2.45, with a half field of 56.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.246 | 0.567 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.677 | 1.799 | air | asphere |
| 3 | -68.154 | 1.597 | 1.583 / 30.2 | element 2, asphere |
| 4 | -11.64 | 0.24 | air | asphere |
| 5 | infinity | -0.08 | air | stop |
| 6 | 2.473 | 1.122 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.571 | 0.1 | air | asphere |
| 8 | -58.401 | 0.33 | 1.65 / 21.5 | element 4, asphere |
| 9 | 2.695 | 0.579 | air | asphere |
| 10 | -319.241 | 0.777 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.438 | 1.558 | air | asphere |
| 12 | -3.862 | 0.669 | 1.544 / 55.9 | element 6, asphere |
| 13 | 10.122 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.39868 | -4.716E-03 | -8.1923E-04 | 6.0939E-05 | -2.0489E-07 | 0 | 0 | 0 |
| 2 | -0.72384 | 6.7133E-03 | -1.4476E-03 | 3.8594E-04 | -2.3776E-05 | -2.9359E-05 | 0 | 0 |
| 3 | -90 | -1.2107E-02 | -1.281E-03 | -1.1348E-03 | 2.9488E-04 | -4.8561E-06 | 0 | 0 |
| 4 | 20.791 | -2.8918E-02 | 2.1244E-02 | -1.145E-02 | 4.188E-03 | -8.3979E-05 | 0 | 0 |
| 6 | 0.72192 | -2.8353E-02 | 2.3906E-02 | -2.0657E-02 | 8.9468E-03 | -1.4562E-03 | 0 | 0 |
| 7 | -1.2876 | 1.1063E-02 | -3.4316E-03 | -7.7383E-03 | 2.1084E-03 | 9.6965E-04 | 0 | 0 |
| 8 | 90 | -1.1093E-01 | 1.1344E-01 | -1.0493E-01 | 5.0264E-02 | -1.1612E-02 | 1.2745E-03 | 0 |
| 9 | -14.01 | -3.4658E-02 | 6.4304E-02 | -4.9486E-02 | 2.2461E-02 | -5.4251E-03 | 5.7687E-04 | 0 |
| 10 | -84.057 | -4.1435E-02 | 7.0107E-03 | -4.9066E-03 | 2.2227E-04 | 6.2619E-04 | -1.0882E-04 | 0 |
| 11 | 2.5307 | -1.5288E-02 | 6.1363E-03 | -8.7534E-03 | 6.6392E-03 | -2.5811E-03 | 4.4902E-04 | 0 |
| 12 | 0.14788 | -4.2799E-02 | 1.7375E-03 | 1.6651E-03 | -3.9255E-04 | 7.1943E-05 | -7.6796E-06 | 3.0704E-07 |
| 13 | -57.47 | -4.2569E-03 | -6.211E-03 | 2.3802E-03 | -5.0751E-04 | 6.1666E-05 | -4.0024E-06 | 1.0864E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.3 | mm | 0.0584 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 23.81 | mm | 0.19 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.38 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.05 | mm | 0.0404 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
