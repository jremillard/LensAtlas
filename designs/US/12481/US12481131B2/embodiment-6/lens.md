# Wide-angle lens, 8 elements, 3.91 mm, f/1.45

- lens: US12481131B2/embodiment-6
- source: US12481131B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 1.45
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length
is 3.91 mm at f/1.45, with a half field of 50.5 degrees.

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
- Half field: 50.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.52 | 1 | 1.618 / 63.4 | element 1 |
| 2 | 3.56 | 2.438 | air |  |
| 3 | 10.43 | 1.22 | 1.686 / 18.4 | element 2, asphere |
| 4 | 15.62 | 2.186 | air | asphere |
| 5 | -5.65 | 1.311 | 1.788 / 47.4 | element 3 |
| 6 | -4.92 | 0.339 | air |  |
| 7 | infinity | -0.239 | air | stop |
| 8 | 11.47 | 2.447 | 1.804 / 46.5 | element 4 |
| 9 | -5.8 | 0.005 | 1.55 / 43.9 |  |
| 10 | -5.8 | 0.6 | 1.74 / 28.3 | element 5 |
| 11 | 22.83 | 0.1 | air |  |
| 12 | 6.59 | 2.374 | 1.747 / 51 | element 6 |
| 13 | -12 | 0.205 | air |  |
| 14 | infinity | -0.047 | air |  |
| 15 | -43.55 | 0.6 | 1.68 / 18.2 | element 7, asphere |
| 16 | 16.44 | 0.936 | air | asphere |
| 17 | -219.06 | 0.874 | 1.66 / 20.4 | element 8, asphere |
| 18 | 96.73 | 1 | air | asphere |
| 19 | infinity | 0.5 | 1.517 / 64.2 |  |
| 20 | infinity | 1.956 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 4.59657 | 1.8005695E-03 | 1.103096E-04 | -1.6805418E-06 | 2.1691017E-07 | -1.7761588E-08 | -9.5951656E-10 |
| 4 | 23.3371 | 3.3086094E-03 | 1.4098352E-04 | 1.6138762E-05 | -3.1307476E-06 | 5.1370487E-07 | -5.0366701E-08 |
| 15 | -90 | 2.8856936E-03 | 1.1260069E-04 | -9.5449206E-06 | -6.8022927E-07 | -3.9442026E-08 | 0 |
| 16 | 23.2069 | -1.7257698E-04 | 4.0986542E-04 | -1.7580613E-05 | 4.9063876E-06 | -5.5524122E-07 | 0 |
| 17 | 90 | -1.3792996E-02 | 8.8510123E-05 | 1.7005525E-04 | 8.6198088E-06 | -3.9043733E-06 | 2.226177E-07 |
| 18 | -49.644 | -6.4341308E-03 | 6.3427783E-05 | 2.2535889E-04 | -2.4925293E-05 | 1.0645735E-06 | -1.6405314E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.87 | mm | 0.055 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 41.81 | mm | 0.334 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.82 | mm | 0.215 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.11 | mm | 0.0409 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -17.48 | mm | 0.14 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -101.56 | mm | 0.812 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
