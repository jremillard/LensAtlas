# Wide-angle lens, 5 elements, 1.48 mm, f/2

- lens: US10459199B2/embodiment-5
- source: US10459199B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- f_number: 2
- half_field_deg: 87
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 8 aspheric surfaces. The focal length is 1.48 mm
at f/2, with a half field of 87 degrees.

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
- Half field: 87.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 12.642 | 0.749 | 1.73 / 54.7 | element 1 |
| 3 | 2.753 | 2.265 | air |  |
| 4 | -5.874 | 2.373 | 1.64 / 24 | element 2, asphere |
| 5 | -3.201 | 0.742 | air | asphere |
| 6 | infinity | 0.146 | air | stop |
| 7 | 4.097 | 1.305 | 1.544 / 56 | element 3, asphere |
| 8 | -1.383 | 0.202 | air | asphere |
| 9 | -0.573 | 0.422 | 1.64 / 24 | element 4, asphere |
| 10 | -1.463 | 0.066 | air | asphere |
| 11 | 1.564 | 0.953 | 1.544 / 56 | element 5, asphere |
| 12 | -9.069 | 0.861 | air | asphere |
| 13 | infinity | 0.4 | 1.517 / 64.2 |  |
| 14 | infinity | 0.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.16688 | 1.7803E-03 | -5.5267E-04 | 6.9503E-05 | 2.8941E-07 | -2.5004E-07 | -4.6159E-08 |
| 5 | -7.4341 | -7.2186E-03 | 1.4539E-03 | -1.6548E-04 | -1.6458E-05 | 2.2013E-06 | 3.2381E-07 |
| 7 | -45.587 | 8.9907E-02 | -1.1772E-01 | 1.3032E-01 | -1.6582E-01 | 4.1379E-02 | -1.4072E-02 |
| 8 | -2.2589 | -1.5762E-01 | 5.7187E-02 | -5.37E-02 | 1.2545E-02 | 4.8024E-04 | -7.8534E-04 |
| 9 | -2.3723 | -1.7358E-01 | 2.289E-01 | -1.5397E-01 | 3.7962E-02 | 8.4236E-03 | 6.2053E-04 |
| 10 | -10.18 | -1.3594E-02 | 3.3268E-02 | -2.4647E-03 | 2.9198E-03 | -1.3962E-03 | 1.8876E-04 |
| 11 | -5.0096 | -2.7651E-03 | 1.1251E-02 | -6.3594E-03 | 9.5113E-04 | -1.8407E-05 | -7.2725E-07 |
| 12 | 14.892 | 7.1775E-02 | -1.7605E-02 | 5.1806E-04 | -6.8488E-06 | 3.5491E-05 | -2.805E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.97 | mm | 0.0398 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.17 | mm | 0.0654 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.07 | mm | 0.0166 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
