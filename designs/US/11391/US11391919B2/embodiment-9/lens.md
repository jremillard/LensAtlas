# Telephoto lens, 6 elements, 13.68 mm, f/3.45

- lens: US11391919B2/embodiment-9
- source: US11391919B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.68
- f_number: 3.45
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 13.68 mm at f/3.45, with a half field of 10.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.063 | 1.541 | 1.534 / 55.9 | element 1, asphere |
| 2 | 34.238 | 0.08 | air | asphere |
| 3 | infinity | 0.092 | air | stop |
| 4 | 28.371 | 0.28 | 1.614 / 26 | element 2, asphere |
| 5 | 4.435 | 0.519 | air | asphere |
| 6 | 16.401 | 0.266 | 1.566 / 37.4 | element 3, asphere |
| 7 | 4.518 | 0.116 | air | asphere |
| 8 | 3.911 | 1.742 | 1.583 / 59.5 | element 4, asphere |
| 9 | -38.773 | 0.786 | air | asphere |
| 10 | -2.608 | 0.399 | 1.566 / 37.4 | element 5, asphere |
| 11 | -77.6 | 0.122 | air | asphere |
| 12 | infinity | -0.072 | air |  |
| 13 | 4.066 | 0.539 | 1.669 / 19.5 | element 6, asphere |
| 14 | 11.03 | 3 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 3.021 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.32896 | 1.2176E-03 | 4.1244E-04 | 9.6363E-05 | -9.5154E-05 | 4.0271E-05 | -7.9417E-06 | 6.7718E-07 |
| 2 | 90 | 9.949E-03 | -1.409E-02 | 1.1137E-02 | -4.687E-03 | 1.068E-03 | -1.2E-04 | 5.2162E-06 |
| 4 | -39.05 | 4.066E-02 | -6.4514E-02 | 5.4239E-02 | -2.5655E-02 | 6.9496E-03 | -1.0048E-03 | 5.9788E-05 |
| 5 | 5.0931 | 3.1533E-02 | -6.4673E-02 | 5.4491E-02 | -2.3974E-02 | 5.0345E-03 | -2.7629E-04 | -4.0207E-05 |
| 6 | 87.329 | -7.4755E-02 | 3.5113E-02 | -9.8477E-03 | -5.9833E-04 | 9.6635E-04 | -1.5327E-04 | 0 |
| 7 | -11.585 | -7.4647E-02 | 5.7922E-02 | -3.4886E-02 | 1.2719E-02 | -2.7238E-03 | 3.2187E-04 | -1.7434E-05 |
| 8 | -21.297 | 3.9115E-02 | -1.5671E-02 | 4.8172E-03 | -7.8973E-04 | 4.3273E-05 | 0 | 0 |
| 9 | 90 | 9.2935E-03 | -8.8059E-03 | 4.8545E-03 | -1.4762E-03 | 1.1261E-04 | 0 | 0 |
| 10 | -14.612 | -5.5281E-03 | -2.0778E-02 | -2.7862E-04 | 7.8794E-03 | -4.1821E-03 | 6.6887E-04 | 0 |
| 11 | -99 | 6.2162E-02 | -2.2506E-03 | -6.6645E-02 | 7.3851E-02 | -3.8595E-02 | 1.0723E-02 | -1.3421E-03 |
| 13 | -31.369 | -3.0851E-03 | 2.9654E-02 | -6.2323E-02 | 5.4894E-02 | -2.7391E-02 | 7.8409E-03 | -1.0568E-03 |
| 14 | -99 | -3.0229E-02 | 1.5315E-02 | -1.1347E-02 | 4.3781E-03 | -7.474E-04 | -2.7886E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.68 | mm | 0.0547 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.19 | mm | 0.0495 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.6 | mm | 0.0688 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.11 | mm | 0.0889 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.19 | mm | 0.0495 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.34 | mm | 0.0747 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
