# Wide-angle lens, 6 elements, 1.928 mm, f/2

- lens: US9897782B1/embodiment-4
- source: US9897782B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.928
- f_number: 2
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens system with
a wide field of view". It has 6 elements and 12 aspheric surfaces. The focal length is 1.928 mm at
f/2, with a half field of 51.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.572 | 0.974 | 1.535 / 56 | element 1, asphere |
| 3 | 1.135 | 1.43 | air | asphere |
| 4 | 11.783 | 1.393 | 1.635 / 23.9 | element 2, asphere |
| 5 | -20.305 | 0.25 | air | asphere |
| 6 | infinity | 0.049 | air | stop |
| 7 | 2.058 | 0.952 | 1.535 / 56 | element 3, asphere |
| 8 | -1.699 | 0.048 | air | asphere |
| 9 | -8.911 | 0.487 | 1.635 / 23.9 | element 4, asphere |
| 10 | 1.722 | 0.11 | air | asphere |
| 11 | 3.216 | 1.251 | 1.535 / 56 | element 5, asphere |
| 12 | -1.809 | 0.152 | air | asphere |
| 13 | 6.854 | 0.919 | 1.635 / 23.9 | element 6, asphere |
| 14 | 1.775 | 0.619 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.167 |  |
| 16 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -4.0343 | 2.571E-03 | 2.8423E-04 | 1.8453E-06 | 4.5036E-07 |
| 3 | -0.79764 | 5.4783E-03 | 6.685E-03 | 5.8629E-04 | 2.5877E-04 |
| 4 | -91.353 | -2.412E-02 | -9.3332E-03 | 4.4933E-03 | -3.1846E-04 |
| 5 | 193.59 | -8.009E-02 | 4.8411E-02 | -1.0213E-02 | 2.1887E-03 |
| 7 | -5.9527 | -1.1428E-02 | 1.0645E-02 | -4.701E-02 | 2.4701E-03 |
| 8 | 0.45848 | 5.3098E-02 | -6.6241E-02 | 1.5815E-02 | 1.5983E-03 |
| 9 | 58.894 | -1.1801E-01 | 9.57E-02 | -1.0347E-01 | 6.0192E-02 |
| 10 | -9.413 | 1.9848E-02 | 4.7669E-03 | -1.6044E-03 | 3.5338E-04 |
| 11 | -0.80747 | -6.3097E-03 | 1.1516E-02 | -2.6958E-03 | 6.7575E-04 |
| 12 | -2.813 | 1.3167E-02 | -6.6287E-04 | -8.2881E-03 | 4.1668E-03 |
| 13 | -94.808 | -4.4008E-02 | -1.6133E-02 | 3.6841E-03 | -1.6409E-03 |
| 14 | -6.3851 | -3.9461E-02 | 4.8178E-03 | -8.6117E-04 | 4.5404E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.928 | mm | 0.00771 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.602 | mm | 0.0288 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.83 | mm | 0.0946 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.901 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.211 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.361 | mm | 0.0189 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated 11.9434), `f_element4` (calculated -2.23292),
  `f_element6` (calculated -4.05728): patent's element focal lengths follow from an index of about
  1.641, not the printed d-line 1.635 (~1% off).
