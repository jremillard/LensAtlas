# Wide-angle lens, 6 elements, 1.83 mm, f/2.15

- lens: US9952410B2/embodiment-7
- source: US9952410B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.15
- half_field_deg: 78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.83 mm at f/2.15, with a half field of 78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.519 | 0.789 | 1.515 / 56.5 | element 1, asphere |
| 2 | 4.234 | 3.273 | air | asphere |
| 3 | -3.058 | 1.488 | 1.652 / 58.5 | element 2, asphere |
| 4 | -3.711 | 2.043 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 4.276 | 0.546 | 1.544 / 56 | element 3, asphere |
| 7 | -4.604 | 0.927 | air | asphere |
| 8 | 20.674 | 1.11 | 1.515 / 56.5 | element 4, asphere |
| 9 | -1.629 | 0.357 | air | asphere |
| 10 | -0.908 | 0.796 | 1.66 / 20.4 | element 5, asphere |
| 11 | -5.386 | 0.057 | air | asphere |
| 12 | -6.041 | 0.662 | 1.544 / 56 | element 6, asphere |
| 13 | -1.213 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -83.839 | 6.2873E-05 | 2.2963E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.4087 | -2.4658E-03 | 1.1594E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.82419 | 7.6847E-03 | 1.2044E-04 | -4.3115E-05 | -6.9055E-06 | 0 | 0 | 0 |
| 4 | -1.8988 | 1.4284E-02 | -1.7168E-03 | 4.6363E-04 | -7.7148E-05 | 0 | 0 | 0 |
| 6 | 2.8929 | 4.325E-02 | -1.189E-02 | 3.7641E-02 | -1.8894E-02 | 4.8398E-03 | 5.9713E-15 | 0 |
| 7 | -8.5404 | 4.9997E-02 | 2.5404E-03 | 1.0369E-02 | 4.131E-03 | 2.6725E-03 | 4.9404E-15 | 0 |
| 8 | 20 | 4.5214E-02 | -2.5373E-02 | 5.9285E-03 | -1.5583E-03 | 1.4995E-13 | 0 | 0 |
| 9 | -3.334 | 3.5922E-02 | -4.6531E-02 | -2.6702E-03 | 5.535E-03 | -7.6672E-04 | 6.6843E-16 | 0 |
| 10 | -1.5093 | 6.4838E-02 | -4.9095E-02 | 2.0687E-03 | 2.8273E-03 | 0 | 0 | 0 |
| 11 | -90 | -5.3418E-02 | 2.4354E-02 | -7.714E-03 | 1.0719E-03 | -3.0278E-05 | 0 | 0 |
| 12 | 4.5673 | -3.9904E-03 | 9.052E-03 | -6.3793E-04 | 6.6118E-05 | -8.2616E-06 | -5.3866E-08 | 0 |
| 13 | -0.91671 | 6.7383E-02 | 2.2236E-02 | -6.9588E-03 | 1.0348E-03 | -8.8587E-05 | 2.9551E-06 | 1.9465E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.62 | mm | 0.061 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -264.52 | mm | 2.12 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.17 | mm | 0.0334 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.78 | mm | 0.0142 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
