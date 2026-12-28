# Miniature camera lens, 6 elements, 3.96 mm, f/1.6

- lens: US9507126B2/embodiment-5
- source: US9507126B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 1.6
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.96 mm at f/1.6, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.266 | air | stop |
| 2 | 2.246 | 0.621 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.113 | 0.05 | air | asphere |
| 4 | 2.852 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.1 | 0.382 | air | asphere |
| 6 | 6.746 | 0.835 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.127 | 0.306 | air | asphere |
| 8 | -1.091 | 0.363 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.132 | 0.05 | air | asphere |
| 10 | 1.639 | 0.561 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.586 | 0.378 | air | asphere |
| 12 | 1.631 | 0.526 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.213 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12383 | -1.2627E-04 | -5.4099E-03 | -3.3894E-03 | -2.9169E-03 | 1.7372E-03 | -2.0834E-03 | 0 |
| 3 | -82.003 | -3.217E-02 | -7.8068E-02 | 1.4478E-01 | -1.4606E-01 | 7.1185E-02 | -1.4082E-02 | 0 |
| 4 | -61.939 | 1.1959E-01 | -5.1951E-01 | 7.8862E-01 | -6.5743E-01 | 2.9922E-01 | -5.568E-02 | 0 |
| 5 | -27.192 | 1.9561E-01 | -5.4167E-01 | 7.2816E-01 | -5.5021E-01 | 2.1492E-01 | -2.9301E-02 | 0 |
| 6 | -85.234 | 2.8233E-03 | -8.8943E-02 | 4.8739E-02 | -1.5793E-02 | -3.363E-02 | 2.1942E-02 | 0 |
| 7 | -8.9837 | -6.8618E-02 | 5.4958E-03 | -6.3931E-02 | 3.8001E-02 | 2.0096E-03 | -5.5167E-03 | 8.5003E-04 |
| 8 | -0.93403 | 1.5424E-01 | -2.3427E-01 | 1.7759E-01 | -4.0767E-02 | -7.0594E-03 | 3.0905E-03 | 0 |
| 9 | -8.7134 | -1.4104E-01 | 1.561E-02 | 4.7887E-02 | -1.751E-02 | -2.1021E-03 | 1.3355E-03 | 0 |
| 10 | -3.6705 | -1.5829E-02 | -1.7644E-02 | 4.3093E-03 | -9.7069E-04 | -2.8992E-04 | 9.3386E-05 | 0 |
| 11 | -37.048 | 1.5697E-01 | -1.6055E-01 | 7.9375E-02 | -2.5472E-02 | 4.485E-03 | -3.1635E-04 | 0 |
| 12 | -1.6416 | -2.7883E-01 | 1.0724E-01 | -2.6049E-02 | 1.5287E-03 | 1.0571E-03 | -2.46E-04 | 1.5705E-05 |
| 13 | -0.98085 | -2.9834E-01 | 1.468E-01 | -5.6894E-02 | 1.4982E-02 | -2.3895E-03 | 2.053E-04 | -7.2541E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.22 | mm | 0.114 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.04 | mm | 0.0323 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.76 | mm | 0.126 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
