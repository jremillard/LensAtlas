# Miniature camera lens, 7 elements, 5.86 mm, f/2.1

- lens: US9772475B2/example-2
- source: US9772475B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.86
- f_number: 2.1
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 5.86 mm at f/2.1, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.247 | 0.53 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -19.282 | 0.082 | air | stop, asphere |
| 3 | -12.336 | 0.25 | 1.6355 / 23.9 | element 2, asphere |
| 4 | -35.693 | 0.03 | air | asphere |
| 5 | 21.621 | 0.593 | 1.5346 / 56.1 | element 3, asphere |
| 6 | -15.538 | 1.104 | air | asphere |
| 7 | -2.332 | 0.502 | 1.6355 / 23.9 | element 4, asphere |
| 8 | -4.683 | 0.04 | air | asphere |
| 9 | 8.514 | 0.651 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 8.868 | 0.283 | air | asphere |
| 11 | 3.047 | 1.022 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 18.389 | 0.63 | air | asphere |
| 13 | 3.882 | 1.047 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 1.959 | 0.55 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.527 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.264E-02 | -5.082E-03 | -6.651E-04 | 1.405E-04 | -3.972E-05 | -1.534E-05 | 1.483E-05 |
| 2 | 0 | 1.818E-02 | -4.778E-02 | 2.785E-02 | -8.59E-03 | 1.17E-03 | 4.453E-05 | -1.634E-05 |
| 3 | 0 | 5.092E-02 | -6.629E-02 | 3.599E-02 | -1.131E-02 | 1.933E-03 | -2.911E-05 | -3.224E-05 |
| 4 | 0 | 4.735E-02 | -4.459E-02 | 1.663E-02 | -3.167E-03 | 1.456E-05 | 1.926E-04 | -4.147E-05 |
| 5 | 0 | 2.314E-02 | -1.34E-02 | 6.956E-03 | -1.123E-03 | 7.064E-05 | -2.643E-05 | 3.924E-06 |
| 6 | 0 | -1.327E-02 | 2.457E-03 | 1.706E-03 | -7.143E-04 | 6.572E-05 | 1.442E-06 | 4.841E-09 |
| 7 | 0 | -1.401E-02 | 6.281E-03 | 3.671E-03 | -9.785E-04 | -1.194E-04 | 2.181E-05 | 6.022E-06 |
| 8 | 0 | -2.634E-02 | 9.741E-03 | -4.836E-04 | 3.794E-04 | -1.563E-04 | 8.296E-06 | 1.995E-06 |
| 9 | 0 | -1.307E-02 | -5.845E-05 | -5.725E-05 | 1.391E-06 | -8.526E-06 | 1.623E-06 | -3.398E-07 |
| 10 | 0 | -2.203E-02 | -1.065E-03 | 1.218E-04 | -3.888E-06 | 6.221E-07 | -6.052E-07 | 1.624E-08 |
| 11 | 0 | -1.995E-02 | -9.27E-04 | -4.11E-05 | -1.979E-05 | 8.362E-07 | 4.005E-07 | -3.072E-08 |
| 12 | 0 | 8.237E-03 | -4.14E-03 | 3.346E-04 | -6.21E-06 | -2.274E-07 | -3.262E-09 | 1.169E-09 |
| 13 | 0 | -6.342E-02 | 5.772E-03 | -1.509E-04 | -2.142E-06 | -8.095E-08 | -4.799E-09 | 7.192E-10 |
| 14 | -3.745 | -2.391E-02 | 2.985E-03 | -1.995E-04 | 4.986E-06 | 1.627E-07 | -1.316E-08 | 2.278E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.86 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.562 | mm | 0.0525 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -29.787 | mm | 0.238 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.006 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.972 | mm | 0.0638 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 243.113 | mm | 1.94 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.676 | mm | 0.0534 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.13 | mm | 0.073 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.8 deg | 4.71 | mm | 0.0942 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
