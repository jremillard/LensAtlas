# Miniature camera lens, 7 elements, 4.2 mm, f/1.55

- lens: US10996435B2/embodiment-4
- source: US10996435B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.55
- half_field_deg: 39.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.2 mm at f/1.55, with a half field
of 39.75 degrees.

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
- Half field: 39.751 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2934 | 0.3087 | 1.546 / 56.11 | element 1, asphere |
| 2 | 2.002 | 0.0822 | air | asphere |
| 3 | 2.1176 | 0.7083 | 1.546 / 56.11 | element 2, asphere |
| 4 | -19.5471 | 0.02 | air | asphere |
| 5 | infinity | 0.02 | air | stop in the patent, stop |
| 6 | 3.4003 | 0.25 | 1.666 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.0756 | 0.3484 | air | 6 in the patent, asphere |
| 8 | 12.4313 | 0.4794 | 1.695 / 49.34 | 7 in the patent, element 4, asphere |
| 9 | -11.3947 | 0.623 | air | 8 in the patent, asphere |
| 10 | -5.0016 | 0.448 | 1.728 / 46.11 | 9 in the patent, element 5, asphere |
| 11 | -2.2648 | 0.02 | air | 10 in the patent, asphere |
| 12 | -3.6062 | 0.6107 | 1.546 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | -2.2955 | 0.2632 | air | 12 in the patent, asphere |
| 14 | -2.6931 | 0.45 | 1.546 / 56.11 | 13 in the patent, element 7, asphere |
| 15 | 2.4503 | 0.5792 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.516 / 56.11 | 15 in the patent |
| 17 | infinity | 0.1163 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.3258 | -1.5643E-02 | -1.049E-02 | -2.6942E-03 | 3.4237E-03 | -8.1079E-04 | 0 | 0 |
| 2 | -9.635 | 5.3634E-02 | -1.2585E-01 | 9.7778E-02 | -3.6595E-02 | 5.0409E-03 | 0 | 0 |
| 3 | -16.0865 | 1.6921E-01 | -2.3324E-01 | 2.5252E-01 | -1.7325E-01 | 7.8611E-02 | -2.1592E-02 | 2.5917E-03 |
| 4 | 3.1693 | -2.9663E-02 | 9.6428E-02 | -1.687E-01 | 1.6971E-01 | -9.5764E-02 | 2.8616E-02 | -3.5841E-03 |
| 6 | -15.6615 | -4.9737E-02 | 1.2067E-01 | -2.3864E-01 | 2.7159E-01 | -1.8133E-01 | 6.6603E-02 | -1.0419E-02 |
| 7 | 1.0639 | -8.3288E-02 | 2.8844E-02 | 3.8419E-02 | -1.5165E-01 | 1.8822E-01 | -1.0866E-01 | 2.4611E-02 |
| 8 | -33.7449 | -1.6402E-02 | -6.5879E-03 | 2.9325E-02 | -9.3314E-02 | 1.2163E-01 | -7.9098E-02 | 2.0197E-02 |
| 9 | -133.3738 | -3.7392E-02 | -3.8382E-02 | 7.4534E-02 | -1.1562E-01 | 9.4542E-02 | -4.1199E-02 | 7.3555E-03 |
| 10 | 0 | -4.0207E-02 | -4.4159E-02 | 9.2073E-03 | 4.794E-03 | 6.2239E-04 | -7.7394E-04 | 8.0012E-05 |
| 11 | -0.2205 | -1.7307E-01 | 2.6742E-01 | -2.1281E-01 | 1.01E-01 | -2.5576E-02 | 2.9796E-03 | -9.8755E-05 |
| 12 | -18.7798 | -3.1439E-01 | 4.4473E-01 | -2.9798E-01 | 1.1137E-01 | -2.2863E-02 | 1.828E-03 | 4.3976E-05 |
| 13 | -0.3192 | 8.6891E-03 | -8.8681E-04 | 4.587E-03 | 6.2987E-04 | -1.4274E-03 | 3.6685E-04 | -2.841E-05 |
| 14 | -0.3933 | -7.3882E-02 | 3.2655E-02 | -4.5719E-03 | 2.2544E-04 | -3.4911E-06 | 5.5681E-07 | 0 |
| 15 | -13.6396 | -4.3626E-02 | 1.5312E-02 | -3.6665E-03 | 5.0867E-04 | -3.9599E-05 | 1.4485E-06 | -1.4827E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -46.106 | mm | 0.369 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.541 | mm | 0.0283 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.646 | mm | 0.0692 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.596 | mm | 0.0688 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.293 | mm | 0.0423 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.934 | mm | 0.0795 | printed | TABLE-US-00010 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.751 deg | 3.582 | mm | 0.0716 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
