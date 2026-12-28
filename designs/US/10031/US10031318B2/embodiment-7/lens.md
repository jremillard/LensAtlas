# Miniature camera lens, 6 elements, 4.65 mm, f/2.25

- lens: US10031318B2/embodiment-7
- source: US10031318B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.25
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.65 mm at f/2.25, with a half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.227 | air | stop |
| 2 | 2.22 | 0.499 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.875 | 0.09 | air | asphere |
| 4 | 8.931 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.436 | 0.227 | air | asphere |
| 6 | infinity | 0.127 | air |  |
| 7 | 20.786 | 0.867 | 1.544 / 55.9 | element 3, asphere |
| 8 | -7.93 | 0.094 | air | asphere |
| 9 | -8.492 | 0.34 | 1.639 / 23.5 | element 4, asphere |
| 10 | 119.274 | 0.383 | air | asphere |
| 11 | 2.504 | 0.64 | 1.544 / 55.9 | element 5, asphere |
| 12 | 6.6 | 0.541 | air | asphere |
| 13 | 4.648 | 0.648 | 1.515 / 56.5 | element 6, asphere |
| 14 | 1.581 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.084354 | -7.2292E-03 | 3.7503E-04 | -1.871E-02 | 1.7132E-02 | -1.0671E-02 | -4.8699E-04 | 0 |
| 3 | -90 | -3.9683E-02 | 1.9007E-02 | -1.2395E-03 | -1.8327E-02 | 7.3977E-03 | -3.2869E-03 | 0 |
| 4 | -90.045 | -6.0139E-02 | 6.0184E-02 | -7.6317E-03 | -1.6924E-02 | 1.6099E-02 | -5.931E-03 | 0 |
| 5 | -59.272 | 2.5945E-02 | -6.7546E-02 | 1.2511E-01 | -1.1749E-01 | 6.1407E-02 | -1.0926E-02 | 0 |
| 7 | 0 | -4.147E-02 | -2.7369E-02 | -8.9222E-03 | 1.7235E-02 | -2.1045E-02 | 1.1088E-02 | 0 |
| 8 | 25.234 | -8.3078E-02 | -5.8574E-02 | 1.424E-01 | -1.4006E-01 | 6.9575E-02 | -1.7595E-02 | 1.6967E-03 |
| 9 | 13.778 | -1.8112E-01 | 6.3472E-02 | 1.1265E-01 | -1.2853E-01 | 5.3255E-02 | -8.7203E-03 | 0 |
| 10 | -1.4264 | -1.9998E-01 | 1.3088E-01 | -2.6058E-02 | -6.6194E-03 | 5.7023E-03 | -1.9728E-03 | 3.0964E-04 |
| 11 | -14.471 | 4.2848E-02 | -7.7179E-02 | 4.7902E-02 | -2.5059E-02 | 8.2103E-03 | -1.6428E-03 | 1.5748E-04 |
| 12 | -73.793 | 8.4772E-02 | -4.6902E-02 | 1.0655E-02 | -8.7444E-04 | -7.9496E-05 | 1.9545E-05 | -1.0023E-06 |
| 13 | -1.6851 | -1.566E-01 | 5.0707E-02 | -4.2214E-03 | -9.1651E-04 | 2.2746E-04 | -1.7922E-05 | 4.8789E-07 |
| 14 | -5.5848 | -5.9563E-02 | 1.4861E-02 | -2.0712E-03 | 1.7534E-05 | 3.0545E-05 | -3.367E-06 | 1.1341E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.85 | mm | 0.0388 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.63 | mm | 0.109 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.67 | mm | 0.0854 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.4 | mm | 0.0992 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.03 | mm | 0.0562 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.02 | mm | 0.0402 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
