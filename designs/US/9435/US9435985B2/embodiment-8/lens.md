# Wide-angle lens, 5 elements, 2.45 mm, f/2.55

- lens: US9435985B2/embodiment-8
- source: US9435985B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.45
- f_number: 2.55
- half_field_deg: 49.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.45 mm at f/2.55, with a half field of 49.1 degrees.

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
- Half field: 49.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.397 | 0.305 | 1.55 / 56 | element 1, asphere |
| 2 | 5.138 | 0.458 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | 8.22 | 0.486 | 1.55 / 56 | element 2, asphere |
| 5 | -2.925 | 0.26 | air | asphere |
| 6 | -2.653 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 7 | 8.925 | 0.05 | air | asphere |
| 8 | -87.593 | 1.11 | 1.55 / 56 | element 4, asphere |
| 9 | -0.823 | 0.079 | air | asphere |
| 10 | 1.474 | 0.495 | 1.55 / 56 | element 5, asphere |
| 11 | 0.63 | 0.75 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.5618 | 9.5453E-02 | -4.4304E-02 | 1.3315E-02 | 2.5906E-02 | -5.2394E-03 | -1.7463E-02 | 0 |
| 2 | -90 | 2.6335E-01 | -4.6505E-01 | 7.4553E-01 | -6.3844E-01 | 1.3396E-01 | 3.2945E-02 | 0 |
| 4 | -89.972 | -1.2857E-01 | -3.2195E-02 | -1.823E+00 | 3.2605E+00 | -6.5509E+00 | 0 | 0 |
| 5 | 10.214 | -3.3123E-01 | 3.6409E-01 | -2.459E+00 | 4.7804E+00 | -4.662E+00 | 0 | 0 |
| 6 | -6.5947 | -6.457E-01 | 1.8845E-01 | 6.7187E-02 | 2.312E-01 | -3.7818E-02 | 0 | 0 |
| 7 | 20.233 | -3.6602E-01 | 6.4707E-02 | 3.3468E-01 | -3.2778E-01 | 9.0373E-02 | 0 | 0 |
| 8 | -90 | 2.5011E-02 | -4.382E-01 | 9.2061E-01 | -1.051E+00 | 7.2308E-01 | -2.9619E-01 | 5.5842E-02 |
| 9 | -2.0618 | -8.2117E-02 | 5.159E-02 | -3.3866E-02 | 3.0042E-03 | 1.7469E-02 | -5.5871E-03 | 0 |
| 10 | -12.583 | -3.1621E-02 | -5.0208E-02 | 3.7204E-02 | -1.2328E-02 | 2.3143E-03 | -2.3281E-04 | 9.5769E-06 |
| 11 | -3.336 | -8.2711E-02 | 2.9035E-02 | -7.7032E-03 | 1.2562E-03 | -1.2497E-04 | 7.5543E-06 | -2.2855E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.45 | mm | 0.0098 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.16 | mm | 0.137 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
