# Miniature camera lens, 8 elements, 5.52 mm, f/1.8

- lens: US11262540B2/embodiment-5
- source: US11262540B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 1.8
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal length
is 5.52 mm at f/1.8, with a half field of 22.6 degrees.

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
- Half field: 22.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.325 | 0.816 | 1.545 / 56.1 | element 1, asphere |
| 2 | 6.32 | 0.535 | air | asphere |
| 3 | infinity | -0.205 | air | stop |
| 4 | 2.873 | 0.575 | 1.545 / 56.1 | element 2, asphere |
| 5 | 13.813 | 0.03 | air | asphere |
| 6 | 4.66 | 0.16 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.733 | 0.186 | air | asphere |
| 8 | 5.323 | 0.359 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.689 | 0.609 | air | asphere |
| 10 | 7.094 | 0.208 | 1.639 / 23.5 | element 5, asphere |
| 11 | 7.835 | 0.199 | air | asphere |
| 12 | 58.599 | 0.406 | 1.672 / 18.8 | element 6, asphere |
| 13 | -58.673 | 0.375 | air | asphere |
| 14 | 1.514 | 0.325 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.314 | 0.366 | air | asphere |
| 16 | 142.857 | 0.761 | 1.688 / 18.7 | element 8, asphere |
| 17 | 3.511 | 0.2 | air | asphere |
| 18 | infinity | 0.11 | 1.517 / 64.2 |  |
| 19 | infinity | 0.107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.39245 | 1.1932E-04 | 8.0959E-04 | -8.6902E-04 | 1.906E-04 | 6.8738E-05 | -1.3004E-05 | 0 |
| 2 | -1.9478 | 3.9517E-03 | -1.3133E-02 | 7.1284E-03 | -1.25E-03 | 4.7403E-05 | 0 | 0 |
| 4 | 0.4307 | 2.4226E-02 | -2.2118E-02 | -1.0389E-03 | 9.3825E-03 | -3.5364E-03 | 0 | 0 |
| 5 | -75.158 | 3.0236E-02 | -3.8967E-02 | 6.4043E-02 | -6.6288E-02 | 3.0402E-02 | -5.3697E-03 | 0 |
| 6 | -10.444 | -1.2099E-01 | 2.3049E-01 | -1.8703E-01 | 8.6067E-02 | -3.4271E-02 | 1.4229E-02 | -3.0092E-03 |
| 7 | -8.5708 | -8.2592E-02 | 2.4203E-01 | -2.1529E-01 | 9.0817E-02 | 7.0803E-04 | -6.9636E-03 | 0 |
| 8 | -9.5921 | -1.319E-02 | 2.8986E-02 | -8.0123E-02 | 1.0982E-01 | -5.6748E-02 | 1.1499E-02 | 0 |
| 9 | 2.0205 | -3.6618E-02 | -2.7624E-02 | 5.8477E-03 | -1.5558E-02 | 5.5312E-02 | -5.3705E-02 | 1.629E-02 |
| 10 | 0.75969 | -1.7908E-01 | 3.0368E-01 | -6.4496E-01 | 7.1197E-01 | -4.5868E-01 | 1.5422E-01 | -2.1553E-02 |
| 11 | -90 | -1.9711E-01 | 4.3135E-01 | -6.7619E-01 | 6.5792E-01 | -3.8918E-01 | 1.2723E-01 | -1.7366E-02 |
| 12 | 50 | -1.0436E-01 | 2.0625E-01 | -1.4579E-01 | 5.7647E-02 | -1.2967E-02 | 1.5208E-03 | -7.8767E-05 |
| 13 | 90 | -1.063E-01 | 1.1738E-01 | -5.0056E-02 | 5.5756E-03 | 4.4246E-03 | -1.7704E-03 | 1.82E-04 |
| 14 | -4.2671 | -1.836E-01 | 9.1247E-02 | -9.0141E-02 | 7.8925E-02 | -3.686E-02 | 8.33E-03 | -7.2271E-04 |
| 15 | -1.6654 | -3.6624E-01 | 4.0388E-01 | -3.8209E-01 | 2.4788E-01 | -1.0099E-01 | 2.4104E-02 | -2.9506E-03 |
| 16 | 18.959 | -3.4287E-01 | 6.3805E-01 | -6.3537E-01 | 3.9994E-01 | -1.6456E-01 | 4.3847E-02 | -7.2748E-03 |
| 17 | -54.326 | -4.2527E-01 | 6.3437E-01 | -5.1373E-01 | 2.6524E-01 | -9.0825E-02 | 2.0541E-02 | -2.948E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | 1.0127E-04 | 7.9184E-06 |
| 16 | 6.8359E-04 | -2.7833E-05 |
| 17 | 2.4309E-04 | -8.7658E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.54 | mm | 0.0523 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.22 | mm | 0.0818 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.99 | mm | 0.0719 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 105.91 | mm | 0.847 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 43.69 | mm | 0.35 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -42.55 | mm | 0.34 | printed | TABLE-US-00012 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.6 deg | 2.39 | mm | 0.0478 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
