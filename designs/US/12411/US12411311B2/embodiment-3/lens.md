# Wide-angle lens, 7 elements, 6.264 mm, f/1.6

- lens: US12411311B2/embodiment-3
- source: US12411311B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.264
- f_number: 1.6
- half_field_deg: 51.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 6 aspheric surfaces. The focal length is 6.264 mm at f/1.6, with a half field of 51.3
degrees.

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
- Half field: 51.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1 | 1.774 / 49.6 | element 1, asphere |
| 2 | 4.456 | 2.94 | air | asphere |
| 3 | -30 | 1.611 | 1.81 / 41 | element 2, asphere |
| 4 | -21 | 0.6 | air | asphere |
| 5 | 21.146 | 2.551 | 1.9537 / 32.32 | element 3, stop |
| 6 | -10.07 | 0 | air |  |
| 7 | -10.07 | 0.8 | 1.5174 / 52.19 | element 4 |
| 8 | 11.606 | 0.633 | air |  |
| 9 | 10.107 | 3.974 | 1.6921 / 54.57 | element 5 |
| 10 | -6.878 | 0 | air |  |
| 11 | -6.878 | 0.806 | 1.9229 / 18.9 | element 6 |
| 12 | -77.195 | 0.205 | air |  |
| 13 | 14.278 | 3.359 | 1.7433 / 49.34 | element 7, asphere |
| 14 | -23.865 | 0.403 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.21 |  |
| 16 | infinity | 8.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 105.63 | -3.6645E-04 | -3.2648E-05 | 9.9226E-07 | 2.0032E-08 | -1.397E-09 |
| 2 | 0.057717 | 6.9303E-04 | -5.4109E-05 | -7.7723E-08 | 1.2845E-07 | 1.3919E-09 |
| 3 | -83.399 | 7.285E-04 | -9.8556E-06 | 1.2989E-06 | 7.2341E-08 | 1.9118E-09 |
| 4 | -14.483 | 1.5478E-04 | -1.0031E-05 | -8.0541E-07 | 1.15E-07 | -2.0905E-10 |
| 13 | 3.8745 | 2.3772E-04 | 2.6665E-05 | -1.6177E-06 | 5.9282E-08 | -7.586E-10 |
| 14 | -11.735 | 9.9744E-04 | 1.0816E-05 | 1.7072E-06 | -8.8881E-08 | 2.6969E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.264 | mm | 0.0251 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.358 | mm | 0.0509 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 79.643 | mm | 0.637 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.409 | mm | 0.0593 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.255 | mm | 0.082 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.519 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.15 | mm | 0.0652 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.442 | mm | 0.0995 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.3 deg | 5.145 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `f_element6` (calculated -8.22682): patent calls the d line 555 nm and its
  f6=-8.15 matches a longer-than-d index; nd 1.9229 gives -8.227.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
