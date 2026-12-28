# Miniature camera lens, 5 elements, 4.684 mm, f/1.6

- lens: US9798111B2/embodiment-4
- source: US9798111B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.684
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.684 mm at
f/1.6, with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | infinity | -0.229 | air |  |
| 3 | 2.227945464 | 0.592 | 1.565 / 58 | element 1, asphere |
| 4 | 5.750957203 | 0.334 | air | asphere |
| 5 | -1.398076791 | 0.2 | 1.632 / 23.4 | element 2, asphere |
| 6 | -2.517640671 | 0.05 | air | asphere |
| 7 | 1.635304546 | 0.518 | 1.565 / 58 | element 3, asphere |
| 8 | 3.580596971 | 0.807 | air | asphere |
| 9 | -7.613832378 | 0.358 | 1.565 / 58 | element 4, asphere |
| 10 | -3.192689176 | 0.759 | air | asphere |
| 11 | 2.8468201 | 0.553 | 1.53 / 55.8 | element 5, asphere |
| 12 | 1.530127437 | 0.4 | air | asphere |
| 13 | infinity | 0.2 | 1.517 / 64.13 |  |
| 14 | infinity | 0.889 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.232782 | 3.255861E-03 | -4.099186E-03 | -3.573271E-03 | 1.400447E-03 | -1.675061E-03 | 2.800297E-04 |
| 4 | 2.128054 | -2.405748E-02 | -3.209015E-02 | 1.015094E-02 | 6.377118E-03 | -5.967127E-03 | 1.136842E-03 |
| 5 | -11.95825 | 3.342821E-02 | -3.127519E-03 | 1.426844E-02 | -4.195191E-03 | -3.657407E-03 | 1.33882E-03 |
| 6 | -31.28485 | 4.272929E-02 | 2.771634E-02 | 1.799014E-03 | -1.586526E-03 | -6.713441E-03 | 2.316695E-03 |
| 7 | -10.49579 | 3.959254E-02 | -2.424518E-02 | 5.346692E-03 | -1.803348E-03 | 1.391711E-03 | -5.970768E-04 |
| 8 | 2.777743 | -4.515479E-02 | 1.288952E-02 | -1.856368E-02 | 6.219327E-03 | -9.279403E-04 | -1.44932E-04 |
| 9 | 21.58668 | -4.161206E-03 | 1.377771E-02 | -5.815097E-03 | 6.207399E-04 | 5.047959E-04 | -3.037476E-04 |
| 10 | -1.496856 | -4.179823E-02 | 3.031237E-02 | -6.745533E-03 | 7.035514E-04 | 3.112372E-04 | 0 |
| 11 | -0.1133905 | -2.328204E-01 | 6.77213E-02 | -1.322223E-02 | -5.582678E-04 | 7.028594E-04 | 0 |
| 12 | -5.701014 | -8.643635E-02 | 2.16913E-02 | -3.252516E-03 | -4.613532E-05 | 6.904817E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.684 | mm | 0.0187 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.049 | mm | 0.0484 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.305 | mm | 0.0424 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.844 | mm | 0.0388 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.425 | mm | 0.0754 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.284 | mm | 0.0583 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- Table 8 repeats the k values of surfaces 10, 11 and 12 as their A14 (misprint). The true A14
  values are not printed and are taken as 0.
