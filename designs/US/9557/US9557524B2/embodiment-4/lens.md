# Miniature camera lens, 5 elements, 6.04 mm, f/2.87

- lens: US9557524B2/embodiment-4
- source: US9557524B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.04
- f_number: 2.87
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 6.04 mm at f/2.87, with a
half field of 32.7 degrees.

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
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2611 | 0.813 | 1.64 / 23.3 | element 1, asphere |
| 2 | 2.48667 | 0.334 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -47.3934 | 1.006 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.60018 | 1.17 | air | asphere |
| 6 | -3.382 | 0.992 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.12963 | 0.475 | air | asphere |
| 8 | -0.84334 | 0.959 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.96392 | 0.05 | air | asphere |
| 10 | 2.71917 | 1.939 | 1.544 / 55.9 | element 5, asphere |
| 11 | -29.6964 | 2 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 1.494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.52311 | -1.72755E-04 | -4.03855E-04 | 1.8008E-04 | 1.62688E-04 | 0 | 0 |
| 2 | 3.1769 | -1.44517E-02 | -2.07054E-02 | 1.26644E-02 | -7.11193E-03 | 0 | 0 |
| 4 | -90 | -2.91633E-02 | -1.10654E-02 | 4.3509E-03 | -6.8727E-03 | 3.91678E-03 | 0 |
| 5 | 0.806692 | -2.13342E-02 | -4.06166E-03 | -2.18997E-04 | -5.7862E-04 | -8.98896E-05 | 2.76678E-06 |
| 6 | 0.763452 | -1.40298E-02 | 1.89814E-04 | -5.57783E-04 | 2.03804E-04 | 0 | 0 |
| 7 | -0.173187 | -5.12916E-03 | -1.48602E-03 | 2.2579E-04 | -2.36862E-05 | 0 | 0 |
| 8 | -1.83378 | -3.9678E-02 | 1.00386E-02 | -8.05941E-04 | 0 | 0 | 0 |
| 9 | -0.982589 | 1.21072E-02 | -1.14956E-03 | 1.99197E-04 | 8.79146E-06 | -3.5968E-06 | 1.63187E-07 |
| 10 | -8.10013 | -2.19741E-03 | 3.51887E-04 | -1.81E-04 | 1.91822E-05 | -8.81348E-07 | 0 |
| 11 | -77.1259 | 1.59275E-03 | -4.7357E-04 | -4.26605E-05 | 6.41126E-06 | -2.75483E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.04 | mm | 0.0242 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.72 | mm | 0.222 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.02 | mm | 0.0402 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.26 | mm | 0.0661 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.68 | mm | 0.0374 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
