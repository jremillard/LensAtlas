# Wide-angle lens, 6 elements, 1.26 mm, f/2.2

- lens: US9952410B2/embodiment-13
- source: US9952410B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 2.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.26 mm at f/2.2, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.397 | 0.75 | 1.544 / 56 | element 1, asphere |
| 2 | 1.429 | 2.333 | air | asphere |
| 3 | -2.356 | 1.418 | 1.639 / 23.5 | element 2, asphere |
| 4 | -2.112 | 0.277 | air | asphere |
| 5 | -5.999 | 1.155 | 1.544 / 56 | element 3, asphere |
| 6 | -1.541 | -0.161 | air | asphere |
| 7 | infinity | 0.404 | air | stop |
| 8 | 9.84 | 1 | 1.535 / 55.8 | element 4, asphere |
| 9 | -1.182 | 0.142 | air | asphere |
| 10 | -1.572 | 0.394 | 1.66 / 20.4 | element 5, asphere |
| 11 | 2.784 | 0.097 | air | asphere |
| 12 | 3.429 | 0.794 | 1.535 / 55.8 | element 6, asphere |
| 13 | -18.009 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.464 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5067 | 1.8523E-03 | -6.098E-04 | 4.5588E-05 | -1.4536E-06 | 1.7727E-08 | 0 | 0 |
| 2 | -0.99897 | 2.7968E-02 | 4.3326E-03 | -8.4285E-04 | 3.8559E-04 | -6.5786E-05 | 0 | 0 |
| 3 | -1.009 | 9.4033E-03 | 1.661E-02 | -1.2685E-02 | 3.8411E-03 | -3.6039E-04 | -1.8237E-05 | 0 |
| 4 | -11.852 | 2.0131E-02 | 3.9954E-02 | -3.2638E-02 | -5.3449E-03 | 1.2335E-02 | -3.668E-03 | 0 |
| 5 | -45.073 | 1.1488E-01 | -1.7695E-01 | 7.8085E-02 | -5.466E-02 | 1.061E-02 | 0 | 0 |
| 6 | -9.1882 | -1.4912E-01 | 1.5852E-01 | -3.0815E-01 | 3.2488E-01 | -1.3145E-01 | 0 | 0 |
| 8 | 63.776 | 1.8047E-01 | -3.3585E-01 | 3.9173E-01 | -2.6983E-01 | 7.225E-02 | 0 | 0 |
| 9 | -1.4405 | 2.7146E-01 | -7.9709E-01 | 1.2827E+00 | -1.08E+00 | 3.8637E-01 | -3.4058E-02 | 0 |
| 10 | -0.28689 | 2.3973E-01 | -1.0513E+00 | 2.1046E+00 | -2.0275E+00 | 8.2107E-01 | -8.6728E-02 | 0 |
| 11 | -33.563 | 1.3813E-01 | -4.0044E-01 | 6.7138E-01 | -5.5588E-01 | 2.2408E-01 | -3.5365E-02 | 0 |
| 12 | -85.535 | 1.4187E-01 | -2.31E-01 | 1.7636E-01 | 4.0887E-05 | -7.4672E-02 | 3.9478E-02 | -6.7203E-03 |
| 13 | -12.828 | -2.2624E-02 | 3.2624E-02 | -2.5116E-02 | -8.4841E-03 | 1.9054E-02 | -8.1071E-03 | 1.0435E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.006 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.78 | mm | 0.0782 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.47 | mm | 0.0118 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.46 | mm | 0.0437 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
