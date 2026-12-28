# Miniature camera lens, 6 elements, 5.22 mm, f/2.35

- lens: US9316811B2/embodiment-4
- source: US9316811B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.22
- f_number: 2.35
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.22 mm at f/2.35, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.304 | air | stop |
| 2 | 1.937 | 0.776 | 1.544 / 55.9 | element 1, asphere |
| 3 | -14.933 | 0.06 | air | asphere |
| 4 | -4.199 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | -25.196 | 0.358 | air | asphere |
| 6 | 7.136 | 0.287 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.542 | 0.377 | air | asphere |
| 8 | -216.942 | 0.326 | 1.634 / 23.8 | element 4, asphere |
| 9 | 224.863 | 0.356 | air | asphere |
| 10 | -31.804 | 0.619 | 1.607 / 26.6 | element 5, asphere |
| 11 | 15.434 | 0.177 | air | asphere |
| 12 | 3.45 | 1.261 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.376 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.03621 | -2.4738E-03 | -1.0983E-02 | 1.6634E-02 | -2.8096E-02 | 1.7629E-02 | -5.6132E-03 | -5.2751E-04 |
| 3 | -90 | -6.2001E-02 | 8.1703E-02 | -9.9086E-02 | 8.55E-02 | -5.0606E-02 | 1.1242E-02 | -2.0947E-05 |
| 4 | -47.175 | -9.0087E-02 | 2.2236E-01 | -2.7255E-01 | 2.2867E-01 | -1.0831E-01 | 2.1304E-02 | 5.8616E-05 |
| 5 | -68.681 | 2.2476E-02 | 3.0846E-02 | 1.2597E-02 | -6.3525E-02 | 6.3478E-02 | -1.8899E-02 | -2.5705E-04 |
| 6 | -90 | -4.0809E-02 | -3.8188E-02 | 9.1279E-02 | -1.1648E-01 | 7.8919E-02 | -1.7622E-02 | 5.6251E-05 |
| 7 | -1 | -5.8868E-02 | 2.916E-02 | -4.8148E-02 | 2.3891E-02 | 1.1239E-02 | -1.7569E-02 | 6.2733E-03 |
| 8 | 1 | -5.7355E-02 | 3.137E-02 | -5.2979E-02 | 2.2514E-02 | -5.8119E-03 | -9.3102E-04 | -5.0454E-04 |
| 9 | 1 | -4.058E-02 | -1.4675E-02 | 8.5632E-03 | -1.8917E-02 | 1.8787E-02 | -9.6624E-03 | 2.0587E-03 |
| 10 | -32.76 | 4.4646E-02 | -9.4895E-02 | 5.9259E-02 | -3.4086E-02 | 1.129E-02 | -1.7159E-03 | 5.5278E-05 |
| 11 | -37.7 | -1.9163E-02 | 7.7369E-03 | -9.3279E-03 | 3.8273E-03 | -7.4676E-04 | 7.2225E-05 | -2.8439E-06 |
| 12 | -11.888 | -1.0803E-01 | 3.9914E-02 | -9.4207E-03 | 1.4482E-03 | -1.3346E-04 | 6.6202E-06 | -1.3565E-07 |
| 13 | -1.3938 | -8.0849E-02 | 2.2553E-02 | -4.9856E-03 | 7.2944E-04 | -6.6068E-05 | 3.243E-06 | -6.4201E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.22 | mm | 0.0209 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.99 | mm | 0.0639 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -174.14 | mm | 1.39 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -174.11 | mm | 1.39 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.03 | mm | 0.136 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.18 | mm | 0.193 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
