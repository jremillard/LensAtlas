# Miniature camera lens, 7 elements, 6 mm, f/2.1

- lens: US9772475B2/example-5
- source: US9772475B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.1
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6 mm at f/2.1, with a half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.722 | 0.535 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -46.957 | 0.079 | air | stop, asphere |
| 3 | -20.768 | 0.275 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 34.881 | 0.024 | air | asphere |
| 5 | 14.193 | 0.648 | 1.5346 / 56.1 | element 3, asphere |
| 6 | -16.365 | 1.11 | air | asphere |
| 7 | -2.414 | 0.39 | 1.6355 / 23.9 | element 4, asphere |
| 8 | -3.528 | 0.063 | air | asphere |
| 9 | 4.793 | 0.547 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 4.454 | 0.426 | air | asphere |
| 11 | 4.019 | 0.94 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 11.443 | 0.436 | air | asphere |
| 13 | 3.724 | 1.018 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 1.987 | 0.52 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.359E-02 | -4.469E-03 | -2.041E-03 | 8.12E-04 | 7.378E-05 | -4.124E-05 | -2.307E-07 |
| 2 | 0 | 1.08E-02 | -4.66E-02 | 2.929E-02 | -8.414E-03 | 9.44E-04 | 2.773E-05 | -1.172E-05 |
| 3 | 0 | 4.918E-02 | -6.65E-02 | 3.681E-02 | -1.103E-02 | 1.621E-03 | -1.727E-04 | 1.995E-05 |
| 4 | 0 | 5.289E-02 | -4.723E-02 | 1.66E-02 | -3.536E-03 | 2.018E-04 | 9.148E-05 | -1.815E-05 |
| 5 | 0 | 2.289E-02 | -1.315E-02 | 6.875E-03 | -1.143E-03 | 9.49E-05 | -2.895E-05 | 4.463E-06 |
| 6 | 0 | -1.38E-02 | 1.696E-03 | 2.492E-03 | -8.062E-04 | 1.068E-04 | -2.532E-05 | 3.318E-06 |
| 7 | 0 | -1.762E-02 | 6.26E-03 | 3.34E-03 | -1.034E-03 | -5.898E-05 | 1.966E-05 | 2.645E-06 |
| 8 | 0 | -2.423E-02 | 9.781E-03 | -3.939E-04 | 3.744E-04 | -1.535E-04 | 8.418E-06 | 2.799E-06 |
| 9 | 0 | -1.671E-02 | 6.725E-04 | 7.323E-06 | 2.023E-06 | -7.353E-06 | 1.664E-06 | -2.502E-07 |
| 10 | 0 | -1.851E-02 | -3.809E-04 | 8.922E-05 | 8.701E-06 | 1.083E-06 | -5.314E-07 | -2.072E-09 |
| 11 | 0 | -1.331E-02 | -2.209E-03 | 1.086E-05 | -2.004E-05 | 8.31E-07 | 4.565E-07 | -2.316E-08 |
| 12 | 0 | 5.541E-05 | -4.116E-03 | 3.528E-04 | -5.49E-06 | -1.607E-07 | 7.459E-10 | 1.183E-09 |
| 13 | 0 | -6.201E-02 | 5.794E-03 | -1.649E-04 | -2.483E-06 | -1.099E-07 | -4.418E-09 | 9.328E-10 |
| 14 | -3.861 | -2.471E-02 | 3.206E-03 | -2.1E-04 | 4.851E-06 | 1.736E-07 | -1.323E-08 | 2.359E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.475 | mm | 0.0518 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.445 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.324 | mm | 0.115 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.925 | mm | 0.111 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -269.532 | mm | 2.16 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.1 | mm | 0.0888 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.009 | mm | 0.0801 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1 deg | 4.71 | mm | 0.0942 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 4.84593): the printed height is that without distortion.
- **Doubtful value** `f_element7` (calculated -10.0128): the patent prints it without the minus sign,
  which the other embodiments have.
