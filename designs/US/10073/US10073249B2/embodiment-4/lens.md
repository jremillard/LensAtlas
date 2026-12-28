# Miniature camera lens, 6 elements, 3.67 mm, f/2.25

- lens: US10073249B2/embodiment-4
- source: US10073249B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.25
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.67 mm at f/2.25, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 2.991 | 0.237 | 1.64 / 23.3 | element 1, asphere |
| 3 | 2.196 | 0.148 | air | asphere |
| 4 | 1.851 | 0.734 | 1.544 / 55.9 | element 2, asphere |
| 5 | 8.75 | 0.156 | air | asphere |
| 6 | 2.009 | 0.243 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.103 | 0.535 | air | asphere |
| 8 | -21.681 | 0.531 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.984 | 0.221 | air | asphere |
| 10 | -3.244 | 0.531 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.151 | 0.04 | air | asphere |
| 12 | -23.523 | 0.668 | 1.64 / 23.3 | element 6, asphere |
| 13 | 1.093 | 0.65 | air | asphere |
| 14 | infinity | 0.195 | 1.517 / 64.2 |  |
| 15 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -15.571 | -3.2894E-02 | -1.2159E-02 | -3.5751E-03 | 2.0298E-02 | -9.8714E-03 | 0 | 0 |
| 3 | -8.8676 | -7.0871E-02 | -2.4757E-03 | -2.6541E-03 | 2.9736E-02 | -1.4663E-02 | 0 | 0 |
| 4 | -2.1774 | -1.8274E-02 | 1.4458E-02 | -1.63E-02 | 1.4206E-02 | -4.9917E-03 | -6.0811E-04 | 0 |
| 5 | 16.856 | -1.1359E-01 | 7.0108E-02 | -8.1089E-02 | 2.5426E-02 | 4.6948E-03 | -3.2431E-03 | 0 |
| 6 | -1.6304 | -1.9574E-01 | -1.2947E-02 | -4.6044E-02 | 4.1365E-02 | -4.9885E-03 | -1.8372E-04 | 0 |
| 7 | -2.68 | -8.4041E-02 | -7.3574E-02 | 2.2372E-02 | 3.7107E-02 | -2.764E-02 | 5.81E-03 | 0 |
| 8 | -1.8516 | -1.6245E-03 | -2.3105E-02 | 2.1309E-02 | -2.4479E-02 | 1.7141E-03 | 6.6992E-03 | -1.7339E-03 |
| 9 | 2.9239 | -6.8169E-03 | -2.1858E-02 | 1.8809E-02 | -1.5772E-02 | 3.2684E-03 | 1.6578E-03 | 0 |
| 10 | -17.332 | -5.7791E-02 | 8.2516E-03 | 3.6085E-02 | -4.9758E-02 | 2.6013E-02 | -5.035E-03 | -2.2847E-05 |
| 11 | -4.4222 | -7.7226E-02 | 9.0074E-02 | -4.7181E-02 | 2.095E-02 | -5.645E-03 | 6.0496E-04 | -8.1459E-06 |
| 12 | -30 | -1.8128E-01 | 1.2762E-01 | -7.0908E-02 | 2.7429E-02 | -5.8259E-03 | 6.4066E-04 | -3.6862E-05 |
| 13 | -6.029 | -9.341E-02 | 5.1871E-02 | -2.1111E-02 | 5.4852E-03 | -8.7507E-04 | 7.7285E-05 | -2.8685E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.61 | mm | 0.117 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.16 | mm | 0.0333 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.96 | mm | 0.28 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.62 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
