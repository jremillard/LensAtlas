# Miniature camera lens, 6 elements, 4.78 mm, f/2.05

- lens: US10031318B2/embodiment-3
- source: US10031318B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.05
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.78 mm at f/2.05, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.408 | air | stop |
| 2 | 1.732 | 0.667 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.455 | 0.078 | air | asphere |
| 4 | 11.13 | 0.26 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.98 | 0.287 | air | asphere |
| 6 | infinity | 0.007 | air |  |
| 7 | 9.873 | 0.49 | 1.544 / 55.9 | element 3, asphere |
| 8 | 11.498 | 0.378 | air | asphere |
| 9 | 5.846 | 0.341 | 1.639 / 23.3 | element 4, asphere |
| 10 | 4.719 | 0.394 | air | asphere |
| 11 | 2.475 | 0.45 | 1.544 / 55.9 | element 5, asphere |
| 12 | 4.333 | 0.443 | air | asphere |
| 13 | 3.596 | 0.533 | 1.514 / 56.8 | element 6, asphere |
| 14 | 1.564 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.37196 | -1.123E-02 | -2.7721E-03 | -5.7758E-03 | -5.5846E-03 | 7.9736E-03 | -5.8472E-03 | 0 |
| 3 | -42.095 | -6.1071E-02 | 4.5866E-02 | 9.393E-03 | -5.7417E-02 | 3.6916E-02 | -8.7035E-03 | 0 |
| 4 | 26.816 | -9.5251E-02 | 1.2687E-01 | -2.3226E-02 | -7.2231E-02 | 7.0612E-02 | -1.8872E-02 | 0 |
| 5 | -88.743 | 1.149E-01 | -2.1947E-01 | 4.8615E-01 | -5.6789E-01 | 3.5338E-01 | -8.04E-02 | 0 |
| 7 | -20.842 | -6.3291E-02 | -1.3178E-02 | 4.6269E-02 | -7.3835E-02 | 5.1714E-02 | -3.5375E-03 | 0 |
| 8 | 17.641 | -6.824E-02 | 3.617E-02 | -4.4271E-02 | -1.6435E-02 | 7.7254E-02 | -5.9515E-02 | 1.6908E-02 |
| 9 | 4.4077 | -1.2257E-01 | 6.9073E-02 | -2.8139E-02 | -2.3998E-02 | 1.8326E-02 | -3.5977E-03 | 0 |
| 10 | -21.202 | -1.3223E-01 | 6.7145E-02 | 5.9169E-03 | -4.3672E-02 | 2.7089E-02 | -6.631E-03 | 5.7174E-04 |
| 11 | -15.011 | 4.0025E-02 | -1.2177E-01 | 8.7533E-02 | -3.7035E-02 | 7.3166E-03 | -4.6464E-04 | -1.009E-05 |
| 12 | -62.436 | 3.9468E-02 | -9.2988E-02 | 6.3506E-02 | -2.5966E-02 | 6.058E-03 | -7.3735E-04 | 3.6334E-05 |
| 13 | -1.5476 | -3.0161E-01 | 1.3678E-01 | -3.4348E-02 | 5.4802E-03 | -5.541E-04 | 3.2515E-05 | -8.4498E-07 |
| 14 | -6.6614 | -1.3571E-01 | 5.7839E-02 | -1.5853E-02 | 2.7663E-03 | -2.9995E-04 | 1.8426E-05 | -4.8553E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.52 | mm | 0.0762 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 116.15 | mm | 0.929 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -43.42 | mm | 0.347 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.78 | mm | 0.0782 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.91 | mm | 0.0473 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
