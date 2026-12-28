# Wide-angle lens, 6 elements, 1.22 mm, f/2.33

- lens: US10215962B2/embodiment-10
- source: US10215962B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.22
- f_number: 2.33
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.22 mm at f/2.33, with a half field of 91 degrees.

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
- Half field: 91.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.866 | 0.8 | 1.545 / 56.1 | element 1, asphere |
| 2 | 0.888 | 2.128 | air | asphere |
| 3 | 16.393 | 1.01 | 1.66 / 20.4 | element 2, asphere |
| 4 | -7.879 | 0.253 | air | asphere |
| 5 | -2.692 | 1.357 | 1.639 / 23.3 | element 3, asphere |
| 6 | -2.211 | -0.061 | air | asphere |
| 7 | infinity | 0.295 | air | stop |
| 8 | 3.182 | 1.455 | 1.544 / 56 | element 4, asphere |
| 9 | -1.298 | 0.035 | air | asphere |
| 10 | -1.087 | 0.62 | 1.66 / 20.4 | element 5, asphere |
| 11 | -16.427 | 0.158 | air | asphere |
| 12 | 2.201 | 1.453 | 1.544 / 56 | element 6, asphere |
| 13 | -8.516 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.718 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5703 | -5.3861E-03 | 3.477E-04 | -9.4205E-06 | 1.051E-07 | 0 | 0 | 0 |
| 2 | -1.0485 | 5.407E-02 | -2.6766E-04 | -4.6776E-04 | 0 | 0 | 0 | 0 |
| 3 | 90 | -1.9294E-02 | -8.9898E-03 | 2.5473E-03 | -2.0136E-03 | 1.4081E-03 | -2.7672E-04 | 0 |
| 4 | 1.7183 | 2.8838E-02 | -3.2392E-02 | 3.5308E-02 | -1.861E-02 | 5.1284E-03 | 1.8579E-03 | 0 |
| 5 | -18.556 | -6.9064E-02 | 6.1406E-02 | -5.6352E-02 | 3.4932E-02 | -9.13E-03 | 0 | 0 |
| 6 | -8.7733 | -1.0327E-01 | 6.4912E-02 | -5.4175E-02 | 3.7146E-02 | -1.3259E-02 | 0 | 0 |
| 8 | -37.799 | 1.0852E-01 | -2.0215E-01 | 2.1833E-01 | -1.5214E-01 | 4.0983E-02 | 0 | 0 |
| 9 | -0.5144 | -1.6256E-01 | 3.0256E-01 | -2.021E-01 | 4.9132E-02 | 1.26E-03 | -1.3563E-03 | 0 |
| 10 | -1.4674 | 2.7544E-02 | -3.8089E-02 | 1.3371E-01 | -1.6254E-01 | 7.7681E-02 | -1.2843E-02 | 0 |
| 11 | -45.129 | 1.5486E-01 | -1.6781E-01 | 1.1851E-01 | -5.6387E-02 | 1.6454E-02 | -2.6557E-03 | 1.8197E-04 |
| 12 | -4.2268 | -6.5415E-03 | 2.8442E-03 | -7.2982E-03 | 6.7542E-03 | -3.3734E-03 | 8.0306E-04 | -7.0105E-05 |
| 13 | -0.9723 | -3.5047E-02 | 3.0881E-02 | -2.2227E-02 | 9.236E-03 | -2.2369E-03 | 2.6183E-04 | -7.845E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.22 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.2 | mm | 0.0656 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.23 | mm | 0.0738 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.79 | mm | 0.0143 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
