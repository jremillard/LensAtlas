# Camera lens, 4 elements, 13.9 mm, f/2.8

- lens: US12730281B2/embodiment-5
- source: US12730281B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.9
- f_number: 2.8
- half_field_deg: 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 13.9 mm at f/2.8, with a half field of 16.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.412 | air |  |
| 2 | 6.0741 | 1.169 | 1.806 / 40.7 | element 1, asphere |
| 3 | -9.7181 | 0.597 | air | asphere |
| 4 | -2.8207 | 0.27 | 1.566 / 37.4 | element 2, asphere |
| 5 | -10.7324 | -0.05 | air | asphere |
| 6 | infinity | 0.08 | air | stop |
| 7 | -60.0268 | 0.286 | 1.639 / 23.5 | element 3, asphere |
| 8 | 5.9838 | 0.409 | air | asphere |
| 9 | 19.9184 | 0.409 | 1.544 / 56 | element 4, asphere |
| 10 | -8.2996 | -0.088 | air | asphere |
| 11 | infinity | 0.513 | air |  |
| 12 | infinity | 14.18 | 1.545 / 56.1 |  |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.706 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0317 | 1.2712886E-04 | 7.959731E-04 | -4.2747457E-04 | 1.0071956E-04 | -9.4580508E-06 | -5.0142196E-07 | 1.6573905E-07 |
| 3 | 2.79505 | 6.5869991E-03 | 1.7045325E-03 | -2.7927149E-03 | 1.3792234E-03 | -3.6607107E-04 | 5.5334936E-05 | -4.4938574E-06 |
| 4 | -11.3526 | 5.5432185E-02 | -6.8979549E-02 | 3.7094063E-02 | -8.9051728E-03 | -1.7583639E-04 | 6.7383681E-04 | -1.7897836E-04 |
| 5 | 0 | 5.6011064E-02 | -2.254095E-02 | -6.011269E-02 | 9.297099E-02 | -6.3133043E-02 | 2.4779679E-02 | -5.9580872E-03 |
| 7 | 0 | -7.5356487E-02 | 1.455297E-01 | -1.5050348E-01 | 1.0013553E-01 | -4.1814682E-02 | 9.0346562E-03 | 8.9450106E-05 |
| 8 | 0.14836 | -6.0097462E-02 | 8.5431726E-02 | -4.7617383E-02 | 2.6933888E-03 | 1.1834679E-02 | -7.8137472E-03 | 2.53906E-03 |
| 9 | 0 | -1.7526599E-02 | -1.1700565E-02 | 3.1611544E-02 | -3.6008118E-02 | 2.4043424E-02 | -9.9479906E-03 | 2.5081153E-03 |
| 10 | 0 | 2.9620605E-03 | -1.4413474E-02 | 2.205501E-02 | -2.1002172E-02 | 1.2878685E-02 | -5.0015807E-03 | 1.1927649E-03 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | -9.4723767E-09 | 0 | 0 | 0 |
| 3 | 1.5233852E-07 | 0 | 0 | 0 |
| 4 | 2.2322783E-05 | -1.3441968E-06 | 2.9089365E-08 | 0 |
| 5 | 8.6667411E-04 | -7.0076214E-05 | 2.4177775E-06 | 0 |
| 7 | -5.781316E-04 | 1.4451083E-04 | -1.5700625E-05 | 6.6349217E-07 |
| 8 | -4.6078811E-04 | 4.3263677E-05 | -1.5572209E-06 | 0 |
| 9 | -3.502387E-04 | 2.0627032E-05 | 0 | 0 |
| 10 | -1.5855362E-04 | 8.9467372E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.9 | mm | 0.0556 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.51 | mm | 0.0681 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.82 | mm | 0.0866 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
