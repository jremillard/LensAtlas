# Miniature camera lens, 6 elements, 5.96 mm, f/2.23

- lens: US9726857B2/embodiment-5
- source: US9726857B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.96
- f_number: 2.23
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.96 mm at f/2.23, with a half field of 22.4 degrees.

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
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.511 | air | stop |
| 2 | 1.936 | 1.097 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.093 | 0.061 | air | asphere |
| 4 | -29.566 | 0.25 | 1.65 / 21.5 | element 2, asphere |
| 5 | 7.051 | 0.095 | air | asphere |
| 6 | 2.897 | 0.28 | 1.65 / 21.5 | element 3, asphere |
| 7 | 2.037 | 0.545 | air | asphere |
| 8 | 9.246 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.345 | 0.197 | air | asphere |
| 10 | -23.104 | 0.34 | 1.65 / 21.5 | element 5, asphere |
| 11 | -4.781 | 1.067 | air | asphere |
| 12 | 8.557 | 0.527 | 1.65 / 21.5 | element 6, asphere |
| 13 | 3.819 | 0.2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.37947 | -1.2114E-02 | 1.8E-02 | -5.4637E-02 | 7.2232E-02 | -5.3347E-02 | 2.0387E-02 | -3.2846E-03 |
| 3 | 24.82 | -1.7976E-01 | 5.2403E-01 | -7.3021E-01 | 6.2503E-01 | -3.241E-01 | 9.196E-02 | -1.0748E-02 |
| 4 | -90 | -2.9206E-01 | 7.3508E-01 | -1.0227E+00 | 8.8822E-01 | -4.7233E-01 | 1.4021E-01 | -1.7533E-02 |
| 5 | 32.091 | -1.426E-01 | 2.6526E-01 | -3.2086E-01 | 2.2392E-01 | -6.5683E-02 | -3.5582E-03 | 4.876E-03 |
| 6 | -1.3375 | -5.7876E-03 | -1.8637E-03 | 2.0456E-02 | 3.9322E-03 | -2.0117E-03 | -1.4591E-03 | 1.4401E-03 |
| 7 | -1.1365 | 4.7289E-03 | 2.7692E-02 | 2.6736E-02 | 5.4937E-03 | -6.739E-03 | -1.2641E-03 | 6.8597E-03 |
| 8 | 55.005 | -1.7243E-01 | 2.4436E-01 | -4.7993E-01 | 7.8261E-01 | -7.466E-01 | 3.6256E-01 | -6.9942E-02 |
| 9 | -28.299 | 5.9883E-02 | 3.03E-02 | -2.4569E-01 | 4.3032E-01 | -3.5251E-01 | 1.3637E-01 | -2.0849E-02 |
| 10 | 90 | -8.5047E-02 | 4.8796E-01 | -8.8116E-01 | 9.4917E-01 | -5.8749E-01 | 1.9215E-01 | -2.6354E-02 |
| 11 | 4.2798 | -4.1521E-02 | 2.4538E-01 | -2.8695E-01 | 2.0861E-01 | -7.5748E-02 | 9.6842E-03 | 1.9078E-04 |
| 12 | -33.5 | -1.7684E-01 | 1.567E-01 | -1.061E-01 | 4.6932E-02 | -1.2877E-02 | 1.9744E-03 | -1.2703E-04 |
| 13 | -51.032 | -1.105E-01 | 6.9226E-02 | -3.421E-02 | 1.0347E-02 | -1.8292E-03 | 1.6542E-04 | -5.4109E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.96 | mm | 0.0238 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.73 | mm | 0.0698 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.11 | mm | 0.0969 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.86 | mm | 0.0469 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.2 | mm | 0.0736 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.09 | mm | 0.0887 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
