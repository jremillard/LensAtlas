# Wide-angle lens, 6 elements, 3 mm, f/2.08

- lens: US9103962B2/embodiment-5
- source: US9103962B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.08
- half_field_deg: 46.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Wide-angle optical lens assembly".
It has 6 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.08, with a half field of
46.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.878 | 1.535 / 56.3 | element 1, asphere |
| 2 | 3 | 2.598 | air | asphere |
| 3 | -1.592 | 0.57 | 1.535 / 56.3 | element 2, asphere |
| 4 | -1.664 | -0.22 | air | asphere |
| 5 | infinity | 0.642 | air |  |
| 6 | 12.904 | 2.16 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.177 | -0.011 | air | asphere |
| 8 | infinity | 0.111 | air | stop |
| 9 | 9.801 | 2.821 | 1.62 / 60.3 | element 4 |
| 10 | -3.069 | 0.248 | air |  |
| 11 | -1.581 | 0.716 | 1.634 / 23.8 | element 5, asphere |
| 12 | -15.161 | 0.1 | air | asphere |
| 13 | 3.154 | 1.087 | 1.535 / 56.3 | element 6, asphere |
| 14 | -100 | 0.3 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 1.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.82456 | 2.3352E-02 | -4.4336E-03 | 6.0322E-04 | -6.0935E-05 | 4.1834E-06 | -1.6274E-07 | 2.6559E-09 |
| 2 | -0.35592 | 3.1635E-02 | 2.0818E-03 | -4.3207E-03 | 1.7759E-03 | -4.3495E-04 | 5.6671E-05 | -2.886E-06 |
| 3 | -3.3473 | -6.9961E-03 | 1.8961E-02 | -1.3215E-02 | 5.0497E-03 | -1.0662E-03 | 1.1757E-04 | -5.3227E-06 |
| 4 | -4.74 | 2.2548E-02 | 4.5611E-03 | -3.0782E-03 | 6.675E-04 | 1.0156E-04 | -4.5737E-05 | 3.6738E-06 |
| 6 | 20 | 8.5017E-02 | -7.8975E-02 | 5.5712E-02 | -2.7369E-02 | 8.3415E-03 | -1.4003E-03 | 9.7612E-05 |
| 7 | -23.119 | -3.171E-02 | 1.234E-03 | 1.3494E-02 | -1.323E-02 | 5.7811E-03 | -1.1826E-03 | 8.6118E-05 |
| 11 | -4.6581 | -6.7087E-03 | -4.4225E-02 | 6.0444E-02 | -4.6944E-02 | 2.0524E-02 | -4.7138E-03 | 4.4412E-04 |
| 12 | 20 | 6.5134E-02 | -4.3657E-02 | 2.6041E-02 | -1.1643E-02 | 3.4033E-03 | -5.5576E-04 | 3.7835E-05 |
| 13 | -7.0022 | -2.0773E-02 | 1.2022E-02 | -6.9643E-03 | 2.2108E-03 | -3.5165E-04 | 2.9128E-05 | -1.1944E-06 |
| 14 | -39.267 | -2.3753E-02 | 1.3182E-02 | -7.7446E-03 | 2.7115E-03 | -5.807E-04 | 7.321E-05 | -3.9945E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 39.32 | mm | 0.315 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.17 | mm | 0.0494 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
