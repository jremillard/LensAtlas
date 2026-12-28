# Miniature camera lens, 6 elements, 4.81 mm, f/2.4

- lens: US9019635B2/embodiment-6
- source: US9019635B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.81
- f_number: 2.4
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.81 mm
at f/2.4, with a half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.644 | 0.746 | 1.514 / 56.8 | element 1, asphere |
| 2 | -59.683 | 0.03 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -19.928 | 0.215 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.233 | 0.519 | air | asphere |
| 6 | -75.426 | 0.293 | 1.583 / 30.2 | element 3, asphere |
| 7 | -16.124 | 0.583 | air | asphere |
| 8 | -1.969 | 0.319 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.774 | 0.08 | air | asphere |
| 10 | 18.898 | 1.257 | 1.53 / 55.8 | element 5, asphere |
| 11 | -0.888 | 0.075 | air | asphere |
| 12 | -0.994 | 0.423 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.301 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.441 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.36125 | -8.3765E-03 | -2.4955E-03 | -9.0322E-04 | -1.4567E-02 | 1.6565E-02 | -9.2532E-03 |
| 2 | 20 | -2.3255E-02 | 3.728E-02 | -1.1036E-02 | -3.8521E-02 | 3.569E-02 | -1.0374E-02 |
| 4 | -30 | -3.3841E-02 | 1.2746E-01 | -9.7338E-02 | 1.303E-02 | 3.1229E-02 | -9.1951E-03 |
| 5 | -11.229 | 6.908E-03 | 1.1049E-01 | -9.2165E-02 | 4.2668E-02 | 7.5981E-03 | 3.6162E-03 |
| 6 | -1 | -1.4034E-01 | -3.3696E-02 | 4.044E-03 | -1.4253E-02 | -1.9669E-02 | 1.6618E-02 |
| 7 | -1 | -9.9023E-02 | -3.9793E-02 | 2.862E-02 | -1.1348E-02 | -8.4276E-03 | 8.6275E-03 |
| 8 | -0.14133 | 1.5727E-01 | -1.6312E-01 | 1.4487E-01 | -7.8379E-02 | 2.3381E-02 | -3.0651E-03 |
| 9 | -0.97707 | 1.0672E-01 | -6.0942E-02 | 4.5054E-02 | -2.0444E-02 | 4.7147E-03 | -4.5758E-04 |
| 10 | -1 | -8.116E-02 | 4.657E-02 | -1.7829E-02 | 3.2375E-03 | -1.0074E-04 | -2.3168E-05 |
| 11 | -2.6913 | -1.3955E-02 | -3.7708E-03 | 9.7148E-03 | -4.2541E-03 | 7.7004E-04 | -5.0682E-05 |
| 12 | -3.4393 | -4.3938E-03 | 7.062E-03 | -9.9534E-04 | 1.7293E-05 | 5.9423E-06 | -3.4061E-07 |
| 13 | -8.8317 | -2.0276E-02 | 4.617E-03 | -8.3517E-04 | 9.0614E-05 | -5.4776E-06 | 1.4575E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.81 | mm | 0.0192 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.09 | mm | 0.281 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.87 | mm | 0.167 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.24 | mm | 0.00992 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
