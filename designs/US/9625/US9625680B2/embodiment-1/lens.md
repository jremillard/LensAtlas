# Miniature camera lens, 5 elements, 3.19 mm, f/2.2

- lens: US9625680B2/embodiment-1
- source: US9625680B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.2
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 3.19 mm at f/2.2, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 2.97 | 0.504 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.537 | 0.109 | air | asphere |
| 4 | 6.189 | 0.513 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.334 | 0.143 | air | asphere |
| 6 | -0.995 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | -2.22 | 0.445 | air | asphere |
| 8 | -2.006 | 0.389 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.53 | 0.05 | air | asphere |
| 10 | 1.277 | 0.892 | 1.639 / 23.5 | element 5, asphere |
| 11 | 1.188 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -47.907 | 1.0783E-01 | -4.364E-01 | 3.2888E-01 | -2.5545E-01 | -2.8005E-02 | -7.8813E-02 |
| 3 | -1 | -3.0762E-01 | -5.0589E-02 | 1.5386E-01 | -1.648E-01 | 1.7647E-01 | -2.0106E-01 |
| 4 | -23.452 | -1.8478E-01 | -1.9062E-01 | 6.0069E-01 | -7.7492E-01 | 7.6303E-01 | -4.0751E-01 |
| 5 | -1 | 6.085E-02 | -4.2386E-01 | 4.6846E-01 | -3.6023E-01 | 2.9848E-01 | -1.2565E-01 |
| 6 | -6.8502 | -1.0885E-01 | -1.4262E-03 | -1.6698E-01 | 3.8505E-01 | -1.5691E-01 | 0 |
| 7 | -50 | 9.1871E-02 | -1.497E-01 | 1.0552E-01 | -5.2244E-02 | 1.611E-02 | 0 |
| 8 | -61.899 | 1.5025E-02 | -1.0523E-01 | -1.0573E-01 | 2.2074E-01 | -1.5772E-01 | 3.7084E-02 |
| 9 | 1.1216 | -1.9372E-01 | 2.0764E-01 | -1.8852E-01 | 7.5487E-02 | 1.1125E-02 | -7.2728E-03 |
| 10 | -13.166 | -1.7433E-01 | -8.4122E-02 | 1.6115E-01 | -8.3709E-02 | 2.041E-02 | -2.2683E-03 |
| 11 | -3.879 | -1.2789E-01 | 5.7388E-02 | -1.8579E-02 | 3.7099E-03 | -4.1697E-04 | 1.8835E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.06 | mm | 0.0245 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.34 | mm | 0.171 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.14 | mm | 0.0731 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
