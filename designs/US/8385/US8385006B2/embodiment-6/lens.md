# Miniature camera lens, 6 elements, 4.75 mm, f/3

- lens: US8385006B2/embodiment-6
- source: US8385006B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 3
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.75 mm at f/3, with a
half field of 30.8 degrees.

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
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.15249 | 0.617 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.3282 | 0.1 | air | asphere |
| 4 | -9.4232 | 0.388 | 1.632 / 23.4 | element 2, asphere |
| 5 | -8.8072 | 0.12 | air | asphere |
| 6 | -17.1677 | 0.3 | 1.614 / 25.6 | element 3, asphere |
| 7 | 3.6255 | 0.899 | air | asphere |
| 8 | -3.1211 | 0.644 | 1.53 / 55.8 | element 4, asphere |
| 9 | -3.1092 | 0.081 | air | asphere |
| 10 | 1.7967 | 0.784 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.44315 | 0.15 | air | asphere |
| 12 | 1.75926 | 0.417 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.95178 | 0.7 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.530262 | -3.52973E-03 | -1.62487E-03 | -1.93803E-02 | -2.9158E-04 | 0 | 0 |
| 3 | -33.5619 | -1.50932E-02 | -2.91399E-02 | -1.36497E-02 | 1.06037E-02 | 0 | 0 |
| 4 | -56.9788 | -4.46232E-03 | -2.29821E-02 | 1.91527E-03 | 1.86133E-02 | -3.35756E-03 | 0 |
| 5 | -1.59941 | -1.83378E-03 | 3.13611E-04 | -7.18608E-04 | -1.63033E-04 | 0 | 0 |
| 6 | 91.3723 | -5.69047E-04 | -9.27822E-05 | 1.69487E-04 | -1.04122E-03 | 0 | 0 |
| 7 | 1.87261 | 2.65235E-02 | -3.18407E-02 | 3.84778E-02 | -1.88278E-02 | 4.71828E-03 | 0 |
| 8 | -30.3803 | 3.31423E-02 | -4.3194E-02 | 1.95554E-02 | -4.38054E-03 | -4.06202E-04 | 0 |
| 9 | 0.362127 | -1.4426E-02 | 2.18114E-02 | -4.20389E-03 | -5.80357E-04 | 1.1072E-04 | 0 |
| 10 | -9.77778 | -5.99117E-02 | 1.69295E-02 | -4.09539E-04 | -8.62579E-04 | 1.18682E-04 | -2.47769E-06 |
| 11 | -19.5351 | -3.18215E-02 | 8.1131E-03 | -1.79669E-03 | 1.31304E-04 | -4.93833E-06 | 0 |
| 12 | -30.5852 | -1.1953E-02 | 6.01147E-04 | 2.02782E-05 | 7.63863E-06 | 1.02917E-06 | -2.6186E-07 |
| 13 | -4.65636 | -2.36748E-02 | 2.24707E-03 | 5.01172E-05 | -1.04778E-05 | -4.84331E-07 | 5.75116E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 171.31 | mm | 1.37 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.85 | mm | 0.0388 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 77.93 | mm | 0.623 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -59.68 | mm | 0.477 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 18.59 | mm | 0.149 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
