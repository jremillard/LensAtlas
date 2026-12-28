# Miniature camera lens, 6 elements, 3.78 mm, f/1.88

- lens: US11249283B2/embodiment-1
- source: US11249283B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 1.88
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.78 mm at f/1.88, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.084 | 0.2 | 1.66 / 20.3 | element 1, asphere |
| 2 | 1.791 | 0.51 | air | asphere |
| 3 | infinity | -0.324 | air | stop |
| 4 | 1.455 | 0.613 | 1.544 / 55.9 | element 2, asphere |
| 5 | 94.996 | 0.05 | air | asphere |
| 6 | 13.73 | 0.2 | 1.66 / 20.3 | element 3, asphere |
| 7 | 4.915 | 0.508 | air | asphere |
| 8 | 5.242 | 0.233 | 1.66 / 20.3 | element 4, asphere |
| 9 | 5.376 | 0.357 | air | asphere |
| 10 | -43.17 | 0.453 | 1.66 / 20.3 | element 5, asphere |
| 11 | -155.578 | 0.291 | air | asphere |
| 12 | 2.141 | 0.698 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.336 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.9719 | -7.9333E-02 | -1.0355E-02 | -6.3745E-03 | 3.0981E-02 | -1.9102E-02 | 3.5459E-03 | 0 |
| 2 | -4.8397 | -7.342E-02 | -5.4323E-02 | 5.4645E-02 | 1.3789E-02 | -3.2493E-02 | 1.2068E-02 | -1.2562E-03 |
| 4 | -0.94822 | 4.6459E-04 | -2.1315E-02 | 1.1726E-01 | -2.2165E-01 | 2.2595E-01 | -9.8579E-02 | 0 |
| 5 | -89.985 | -9.4213E-02 | 2.0325E-01 | -3.3116E-01 | 3.6416E-01 | -2.2466E-01 | 4.3511E-02 | 0 |
| 6 | -90 | -1.5885E-01 | 3.4448E-01 | -4.4879E-01 | 4.8834E-01 | -3.3313E-01 | 1.0224E-01 | 0 |
| 7 | -52.358 | -1.8004E-02 | 1.2518E-01 | -8.733E-02 | 7.0683E-02 | -6.2646E-02 | 3.9516E-02 | 0 |
| 8 | -76.687 | -8.2194E-02 | 5.1517E-02 | -4.0894E-01 | 1.0407E+00 | -1.4644E+00 | 1.0416E+00 | -3.0347E-01 |
| 9 | 20 | -1.4356E-01 | 3.2163E-02 | -1.3553E-01 | 1.7938E-01 | -1.4575E-01 | 4.7212E-02 | 0 |
| 10 | -50 | -5.1049E-02 | 9.8286E-03 | 7.5016E-02 | -5.2434E-01 | 7.5954E-01 | -5.0258E-01 | 1.2315E-01 |
| 11 | -1 | -2.0088E-01 | 4.2961E-01 | -5.7488E-01 | 4.3217E-01 | -1.9502E-01 | 4.8607E-02 | -5.0325E-03 |
| 12 | -18.003 | -2.5902E-01 | 2.0635E-01 | -1.206E-01 | 4.3956E-02 | -9.1216E-03 | 9.9822E-04 | -4.5149E-05 |
| 13 | -6.3126 | -8.4289E-02 | 3.5247E-02 | -9.7627E-03 | 1.0664E-03 | 5.8947E-05 | -2.3436E-05 | 1.4618E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.47 | mm | 0.212 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.7 | mm | 0.0936 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 188.55 | mm | 1.51 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -90.64 | mm | 0.725 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.54 | mm | 0.0763 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
