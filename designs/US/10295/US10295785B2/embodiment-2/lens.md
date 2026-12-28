# Wide-angle lens, 7 elements, 6.229 mm, f/1.4

- lens: US10295785B2/embodiment-2
- source: US10295785B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.229
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.229 mm at
f/1.4, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.537 | air | stop |
| 2 | 6.268457923 | 0.503 | 1.565 / 54.5 | element 1, asphere |
| 3 | 8.862321202 | 0.164 | air | asphere |
| 4 | 3.994301038 | 0.382 | 1.661 / 20.4 | element 2, asphere |
| 5 | 4.463681413 | 0.761 | air | asphere |
| 6 | -13.64608723 | 0.795 | 1.565 / 58 | element 3, asphere |
| 7 | -4.693818346 | 0.189 | air | asphere |
| 8 | 189.2066509 | 0.635 | 1.661 / 20.4 | element 4, asphere |
| 9 | 16.14774376 | 0.215 | air | asphere |
| 10 | -6.596723411 | 2.432 | 1.565 / 58 | element 5, asphere |
| 11 | -3.536832972 | 0.061 | air | asphere |
| 12 | -3.154411796 | 1.669 | 1.565 / 58 | element 6, asphere |
| 13 | -2.377478138 | 0.05 | air | asphere |
| 14 | 2.54248268 | 1.112 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.478713678 | 1 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.603552 | 7.771509E-04 | -4.284622E-04 | 7.835291E-05 | -1.236338E-05 |
| 3 | 12.74031 | -1.089563E-02 | 2.029721E-03 | -2.927208E-04 | 7.471154E-06 |
| 4 | -0.4931743 | -1.767131E-02 | -9.913144E-05 | 1.018247E-04 | -2.190782E-05 |
| 5 | 1.686916 | -1.147187E-02 | -2.569835E-03 | 4.415581E-04 | -5.371533E-05 |
| 6 | 26.5044 | 1.405912E-03 | -1.501999E-03 | 2.705469E-04 | -5.095609E-05 |
| 7 | -1.144696 | -3.954969E-03 | -1.411451E-04 | -4.645887E-05 | -1.240304E-05 |
| 8 | 50 | -1.931298E-02 | -4.187088E-04 | 6.708703E-05 | -2.856275E-05 |
| 9 | 20.55089 | -1.173428E-02 | 3.019967E-04 | 1.232577E-05 | -1.543451E-06 |
| 10 | -2.341194 | 6.006689E-03 | -1.70085E-04 | -9.717589E-07 | 1.457493E-07 |
| 11 | -8.571104 | -4.31907E-03 | 2.018706E-04 | 1.595419E-06 | -3.834201E-07 |
| 12 | -10.12573 | -4.37107E-03 | 1.556176E-04 | 9.505758E-06 | -7.078334E-07 |
| 13 | -2.510254 | -3.533137E-03 | -7.46275E-06 | -7.412819E-08 | 2.331354E-07 |
| 14 | -5.181901 | -2.030329E-03 | -6.328541E-05 | 1.745298E-06 | -2.685927E-08 |
| 15 | -3.091851 | -2.563047E-03 | 5.575426E-05 | -9.0861E-07 | 4.077115E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2293 | mm | 0.0249 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 35.3 | mm | 0.282 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 42.97 | mm | 0.344 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.23 | mm | 0.0978 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -26.52 | mm | 0.212 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.45 | mm | 0.0836 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.58 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.11 | mm | 0.0729 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 43.4073), `f_element4` (calculated -26.7478): patent
  computes focal lengths at 555 nm; the table's indices are d-line (about 1% for high-dispersion
  elements).
