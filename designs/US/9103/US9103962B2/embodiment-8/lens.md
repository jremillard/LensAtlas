# Wide-angle lens, 6 elements, 2.26 mm, f/2.08

- lens: US9103962B2/embodiment-8
- source: US9103962B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.26
- f_number: 2.08
- half_field_deg: 52.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Wide-angle optical lens assembly".
It has 6 elements and 10 aspheric surfaces. The focal length is 2.26 mm at f/2.08, with a half field
of 52.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.334 | 0.8 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.346 | 2.066 | air | asphere |
| 3 | -2.024 | 0.5 | 1.543 / 56.5 | element 2, asphere |
| 4 | -1.925 | 0.466 | air | asphere |
| 5 | 38.978 | 0.747 | 1.53 / 55.8 | element 3, asphere |
| 6 | -3.181 | -0.106 | air | asphere |
| 7 | infinity | 0.961 | air | stop |
| 8 | 15.711 | 0.825 | 1.622 / 53.2 | element 4 |
| 9 | -2.752 | 0.564 | air |  |
| 10 | -1.272 | 0.5 | 1.65 / 21.4 | element 5, asphere |
| 11 | -10.028 | 0.1 | air | asphere |
| 12 | 1.943 | 1.156 | 1.53 / 55.8 | element 6, asphere |
| 13 | -6.779 | 0.45 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.965 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.399E-02 | -4.4211E-03 | 6.0409E-04 | -6.0862E-05 | 4.1886E-06 | -1.6226E-07 | 2.7016E-09 |
| 2 | -0.71166 | 3.6548E-02 | 5.7988E-03 | -5.2099E-03 | 2.067E-03 | -5.2195E-04 | 6.6461E-05 | -3.5687E-06 |
| 3 | -3.1819 | -5.9069E-04 | 1.623E-02 | -1.508E-02 | 5.9204E-03 | -1.16E-03 | 1.1188E-04 | -4.1515E-06 |
| 4 | -6.966 | -2.3351E-03 | 3.315E-02 | -2.3868E-02 | 9.4665E-03 | -2.1016E-03 | 2.7652E-04 | -1.8427E-05 |
| 5 | -72.799 | 6.8851E-02 | -4.98E-02 | 2.5749E-02 | -1.0921E-02 | 3.0943E-03 | -4.9383E-04 | 4.8528E-05 |
| 6 | -49.854 | -1.2637E-01 | 1.4069E-01 | -1.1662E-01 | 6.1544E-02 | -1.922E-02 | 3.2711E-03 | -1.3128E-04 |
| 10 | -5.9999 | -4.7753E-03 | -3.6648E-02 | 4.8991E-02 | -3.9699E-02 | 1.8126E-02 | -4.2945E-03 | 4.1361E-04 |
| 11 | -30 | 6.5712E-02 | -4.3012E-02 | 2.8514E-02 | -1.4035E-02 | 4.4318E-03 | -7.6293E-04 | 5.3911E-05 |
| 12 | -13.72 | -1.3541E-02 | 6.6204E-03 | -3.0431E-03 | 6.6507E-04 | -3.3237E-06 | -1.4938E-05 | 1.2356E-06 |
| 13 | -0.86402 | -1.9609E-02 | 1.2702E-02 | -6.7359E-03 | 2.3591E-03 | -5.2337E-04 | 6.8163E-05 | -3.8474E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.26 | mm | 0.00904 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.08 | mm | 0.209 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.58 | mm | 0.0446 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
