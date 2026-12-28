# Wide-angle lens, 6 elements, 3.21 mm, f/2.04

- lens: US9557534B1/embodiment-5
- source: US9557534B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.04
- half_field_deg: 67.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.21 mm at f/2.04, with a half field of 67.5 degrees.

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
- Half field: 67.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.836 | 0.633 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.066 | 1.682 | air | asphere |
| 3 | -8.072 | 1.495 | 1.544 / 55.9 | element 2, asphere |
| 4 | -4.411 | 0.08 | air | asphere |
| 5 | infinity | -0.04 | air | stop |
| 6 | 2.826 | 1.657 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.233 | 0.1 | air | asphere |
| 8 | -100 | 0.391 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.151 | 0.293 | air | asphere |
| 10 | -100 | 0.877 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.888 | 1.593 | air | asphere |
| 12 | -4.911 | 0.478 | 1.544 / 55.9 | element 6, asphere |
| 13 | 7.715 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.72993 | 1.4746E-02 | -4.0198E-03 | 3.217E-04 | -8.581E-06 | 0 | 0 | 0 |
| 2 | -0.44819 | 3.6077E-02 | 3.0588E-03 | -4.3961E-03 | 1.8803E-03 | -3.1179E-04 | 0 | 0 |
| 3 | -70.859 | -1.7092E-02 | 2.3448E-03 | -1.8404E-03 | -1.6826E-04 | 1.3044E-04 | 0 | 0 |
| 4 | -2.7583 | -1.6435E-02 | 1.2475E-03 | -3.5526E-04 | 1.1688E-04 | 1.1775E-04 | 0 | 0 |
| 6 | 0.68286 | -1.5535E-02 | 2.9194E-03 | -4.9188E-03 | 2.0479E-03 | -5.6253E-04 | 0 | 0 |
| 7 | -0.51436 | 2.4733E-02 | -1.5489E-02 | 2.6554E-03 | 3.456E-04 | -2.0235E-04 | 0 | 0 |
| 8 | -74.535 | -1.226E-01 | 7.5842E-02 | -5.5004E-02 | 2.6164E-02 | -6.2168E-03 | 5.9663E-04 | 0 |
| 9 | -10.232 | -2.2639E-02 | 2.7206E-02 | -1.4091E-02 | 4.3509E-03 | -6.7696E-04 | 3.9251E-05 | 0 |
| 10 | 54.872 | 1.7569E-03 | 8.8593E-03 | 2.8537E-03 | -3.2544E-03 | 1.0039E-03 | -1.1138E-04 | 0 |
| 11 | -0.80147 | 4.3478E-03 | -1.5308E-03 | 5.0148E-03 | -1.9549E-03 | 6.2616E-04 | -7.8652E-05 | 0 |
| 12 | -0.057902 | -2.718E-02 | 3.4637E-03 | 1.2827E-03 | -4.0005E-04 | 4.0759E-05 | -1.2459E-06 | -1.7245E-08 |
| 13 | -58.479 | -7.2582E-03 | -1.5857E-03 | 5.607E-04 | -8.5071E-05 | 7.764E-06 | -4.8145E-07 | 1.4944E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.25 | mm | 0.05 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.62 | mm | 0.125 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
