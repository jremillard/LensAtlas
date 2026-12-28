# Miniature camera lens, 7 elements, 4.7 mm, f/2.05

- lens: US9213168B2/embodiment-7
- source: US9213168B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.05
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.7 mm at f/2.05, with a
half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.552 | 0.644 | 1.544 / 55.9 | element 1, asphere |
| 2 | -59.2347 | -0.019 | air | asphere |
| 3 | infinity | 0.087 | air | stop |
| 4 | -36.6972 | 0.271 | 1.65 / 21.4 | element 2, asphere |
| 5 | 11.5392 | 0.443 | air | asphere |
| 6 | -9.4056 | 0.326 | 1.544 / 55.9 | element 3, asphere |
| 7 | -65.634 | 0.074 | air | asphere |
| 8 | 5.5081 | 0.488 | 1.544 / 55.9 | element 4, asphere |
| 9 | -26.5485 | 0.512 | air | asphere |
| 10 | -1.45584 | 0.3 | 1.65 / 21.4 | element 5, asphere |
| 11 | -2.0803 | 0.035 | air | asphere |
| 12 | 5.5269 | 1.196 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.78164 | 0.381 | air | asphere |
| 14 | -3.7794 | 0.45 | 1.53 / 55.8 | element 7, asphere |
| 15 | 1.86443 | 0.7 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.24996 | -6.55257E-03 | -1.7731E-02 | 3.02431E-02 | -3.30032E-02 | 1.72237E-02 | -4.03478E-03 |
| 2 | -50 | -5.28204E-02 | 7.30552E-02 | -4.28443E-02 | -2.9421E-03 | 1.22346E-02 | -3.9352E-03 |
| 4 | -50 | -8.7385E-02 | 1.14595E-01 | -6.87772E-02 | 4.82093E-03 | 1.37324E-02 | -4.15965E-03 |
| 5 | -50 | -5.59195E-02 | 5.56109E-02 | -3.9965E-02 | 1.66795E-02 | -3.82242E-03 | 1.09866E-03 |
| 6 | -14.728 | -4.28602E-02 | -1.89061E-02 | 6.43553E-03 | -4.33981E-03 | -5.02596E-05 | -4.36603E-09 |
| 7 | -50 | -8.75294E-02 | 1.9517E-02 | -1.44992E-02 | 2.16819E-03 | 4.6511E-04 | -4.14156E-04 |
| 8 | -50 | -5.93688E-02 | -8.93391E-03 | 5.53314E-03 | -1.19246E-03 | -1.164E-03 | 5.27523E-04 |
| 9 | 3 | -3.06406E-02 | -3.18133E-02 | 7.75816E-03 | 1.04262E-03 | -4.08272E-04 | -4.7833E-05 |
| 10 | -2.11829 | 1.22411E-01 | -1.71303E-01 | 9.38898E-02 | -4.15955E-02 | 1.36852E-02 | -1.99216E-03 |
| 11 | -7.16778 | 2.60299E-02 | -5.34072E-02 | 2.73223E-02 | -1.1173E-02 | 2.93311E-03 | -2.75785E-04 |
| 12 | 2.1305 | -5.78245E-02 | 2.40501E-02 | -7.84867E-03 | 5.33907E-04 | -1.75044E-05 | 1.26961E-05 |
| 13 | -4.68712 | -1.04836E-02 | -7.74761E-03 | 9.20324E-03 | -3.68429E-03 | 5.84664E-04 | -3.16505E-05 |
| 14 | -19.2871 | -5.71189E-02 | 6.98751E-03 | -1.87842E-04 | 5.07686E-06 | 1.9067E-06 | -2.77147E-07 |
| 15 | -7.1832 | -2.59797E-02 | 4.42064E-03 | -5.99594E-04 | 5.2545E-05 | -2.78886E-06 | 6.51816E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.48 | mm | 0.108 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.22 | mm | 0.162 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.43 | mm | 0.0674 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.21 | mm | 0.0737 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
