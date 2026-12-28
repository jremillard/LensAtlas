# Miniature camera lens, 6 elements, 3.79 mm, f/2.15

- lens: US9235027B2/embodiment-10
- source: US9235027B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.15
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.79 mm at f/2.15, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.277 | air | stop |
| 2 | 1.589 | 0.495 | 1.55 / 56.5 | element 1, asphere |
| 3 | 15.292 | 0.062 | air | asphere |
| 4 | 2.621 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.474 | 0.355 | air | asphere |
| 6 | 10.795 | 0.715 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.031 | 0.242 | air | asphere |
| 8 | -1.085 | 0.271 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.539 | 0.03 | air | asphere |
| 10 | 2.281 | 0.67 | 1.535 / 55.7 | element 5, asphere |
| 11 | -97.719 | 0.614 | air | asphere |
| 12 | -2.729 | 0.32 | 1.535 / 55.7 | element 6, asphere |
| 13 | 4.685 | 0.31 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.040469 | 1.0984E-02 | 1.8239E-02 | -2.3862E-02 | 5.0989E-02 | -1.6604E-02 | 2.3972E-03 | -2.1914E-03 |
| 3 | -28.836 | -4.669E-02 | 2.2612E-01 | -3.0115E-01 | 2.0548E-01 | -4.7578E-02 | -1.7646E-02 | -1.3689E-02 |
| 4 | -23.977 | -4.2646E-02 | 1.6875E-01 | -1.8456E-01 | 1.336E-02 | 2.5968E-03 | 2.8969E-02 | -5.6179E-02 |
| 5 | -3.2364 | -3.6942E-02 | 1.8946E-01 | -1.0378E-01 | 1.7873E-03 | -4.0393E-04 | -1.1517E-02 | 2.8884E-02 |
| 6 | -1 | -6.078E-02 | 3.6501E-02 | -6.9126E-02 | 7.0323E-02 | -6.8708E-03 | 2.494E-02 | -2.0075E-02 |
| 7 | 6.8775 | -5.6584E-02 | 5.1218E-02 | -1.5544E-01 | 2.3991E-01 | -2.2834E-01 | 1.2612E-01 | -2.7294E-02 |
| 8 | -4.3219 | 2.1593E-02 | 1.7398E-02 | 3.5607E-03 | -4.1205E-03 | 1.1504E-03 | 1.0896E-03 | -7.827E-04 |
| 9 | -0.94424 | 8.7387E-02 | -9.1194E-03 | 1.9615E-02 | -5.3739E-03 | -7.7406E-04 | 1.265E-04 | 0 |
| 10 | -24.672 | 2.0386E-02 | -1.2516E-01 | 1.129E-01 | -6.2672E-02 | 1.7552E-02 | -2.3796E-03 | 1.3325E-04 |
| 11 | -30 | 6.6872E-02 | -1.2942E-01 | 8.7942E-02 | -3.5543E-02 | 8.6329E-03 | -1.2172E-03 | 7.8633E-05 |
| 12 | 0.61317 | -2.8767E-02 | -6.6118E-02 | 6.1606E-02 | -2.1036E-02 | 3.6656E-03 | -3.1359E-04 | 1.0723E-05 |
| 13 | 0.20596 | -8.7673E-02 | -1.4839E-02 | 2.5852E-02 | -1.1063E-02 | 2.2708E-03 | -2.2617E-04 | 8.6735E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.71 | mm | 0.0457 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.41 | mm | 0.0513 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.5 | mm | 0.06 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.18 | mm | 0.0334 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.18 | mm | 0.0254 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
