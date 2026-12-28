# Wide-angle lens, 6 elements, 1.71 mm, f/2.45

- lens: US9952412B2/embodiment-6
- source: US9952412B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.71
- f_number: 2.45
- half_field_deg: 63.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.71 mm at f/2.45, with a half field of 63.3 degrees.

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
- Half field: 63.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.609 | 0.729 | 1.545 / 56 | element 1, asphere |
| 2 | 2.342 | 0.439 | air | asphere |
| 3 | 5.388 | 0.286 | 1.671 / 19.5 | element 2, asphere |
| 4 | 4.687 | 0.069 | air | asphere |
| 5 | infinity | 0.027 | air | stop |
| 6 | 6.208 | 0.705 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.539 | 0.137 | air | asphere |
| 8 | 2.075 | 0.578 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.699 | 0.04 | air | asphere |
| 10 | -4.523 | 0.291 | 1.639 / 23.5 | element 5, asphere |
| 11 | 2.216 | 0.838 | air | asphere |
| 12 | 1.183 | 0.331 | 1.671 / 19.5 | element 6, asphere |
| 13 | 1.082 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.1942 | 1.7584E-01 | -9.5081E-02 | 4.0352E-02 | -1.0212E-02 | 1.3538E-03 | -6.7979E-05 | 0 |
| 2 | -89.519 | 9.2665E-01 | -2.3953E+00 | 8.44E+00 | -2.0164E+01 | 2.8857E+01 | -1.6512E+01 | 0 |
| 3 | -36.365 | -1.0422E-01 | 8.183E-02 | 1.9484E+00 | -6.7716E+00 | 4.6116E+00 | 0 | 0 |
| 4 | -66.302 | 2.9357E-02 | 7.0083E-01 | 4.5873E+00 | -2.077E+01 | 2.2509E+01 | 0 | 0 |
| 6 | 90 | -2.4975E-01 | 2.0595E+00 | -1.392E+01 | 7.9529E+01 | -2.4867E+02 | 2.9129E+02 | 0 |
| 7 | 1.7805 | -6.9738E-01 | 1.7454E+00 | -1.7789E+00 | -1.305E+00 | 5.1017E+00 | -4.5167E+00 | 0 |
| 8 | -56.603 | -1.4643E-01 | -8.2396E-01 | 5.7298E+00 | -1.3446E+01 | 1.5763E+01 | -8.7088E+00 | 1.492E+00 |
| 9 | -3.7942 | 7.8062E-02 | -1.3576E+00 | 4.7329E+00 | -9.0823E+00 | 9.2116E+00 | -4.0327E+00 | 4.1221E-01 |
| 10 | 17.935 | 2.3613E-01 | -4.3074E-01 | 3.0192E-01 | -2.1373E-01 | -1.7423E+00 | 3.2296E+00 | -1.4276E+00 |
| 11 | -23.742 | 1.714E-01 | 2.3584E-01 | -1.2717E+00 | 1.8107E+00 | -1.2813E+00 | 4.6639E-01 | -6.9967E-02 |
| 12 | -6.4888 | 3.1267E-02 | -3.396E-01 | 2.947E-01 | -1.225E-01 | 2.8884E-02 | -3.7904E-03 | 2.174E-04 |
| 13 | -2.3597 | -1.6403E-01 | -8.0552E-03 | 5.8058E-02 | -3.4883E-02 | 1.0069E-02 | -1.4463E-03 | 8.1886E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.71 | mm | 0.00684 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -64.19 | mm | 0.514 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 58.78 | mm | 0.47 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 59.7715): weak meniscus element (radii 3 decimals), so
  the printed 58.78 cannot be reproduced more closely than about 2%.
