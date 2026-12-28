# Wide-angle lens, 7 elements, 4.562 mm, f/1.8714

- lens: US12560782B2/embodiment-2
- source: US12560782B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.562
- f_number: 1.8714
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 4.562 mm at f/1.87, with a half field of
50.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.2208 | 0.6 | 1.777 / 49.6 | element 1 |
| 2 | 4.6587 | 4.8374 | air |  |
| 3 | -2.9907 | 1.3789 | 1.586 / 34.7 | element 2, asphere |
| 4 | -5.2871 | 0.1 | air | asphere |
| 5 | 6.7569 | 2.6405 | 1.608 / 28 | element 3, asphere |
| 6 | -29.259 | 0.6275 | air | asphere |
| 7 | -18.2154 | 1.015 | 1.535 / 66 | element 4 |
| 8 | -10.2202 | 0 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 7.2801 | 2.4907 | 1.606 / 61.3 | element 5 |
| 11 | -6 | 0.6 | 1.762 / 27.6 | element 6 |
| 12 | 6.0978 | 0.1 | air |  |
| 13 | 7.0663 | 1.9275 | 1.623 / 60.3 | element 7, asphere |
| 14 | -10.4315 | 2.7218 | air | asphere |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.4 | 1.519 / 64.2 |  |
| 18 | infinity | 3.8082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.34648 | 2.77606E-03 | -1.20855E-04 | 2.09243E-07 | 0 |
| 4 | -2.44187 | 2.42651E-03 | -2.0045E-05 | -1.37096E-06 | 0 |
| 5 | -0.242564 | -5.40172E-05 | 2.86947E-05 | 1.94235E-07 | 0 |
| 6 | -78.0509 | -9.03204E-05 | 6.4223E-05 | -5.88885E-08 | 0 |
| 13 | 0 | 3.37739E-04 | 2.8934E-05 | -9.00864E-07 | 3.40525E-08 |
| 14 | 0 | 1.09522E-03 | 3.44935E-05 | -3.86445E-08 | 4.16807E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5625 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.0064 | mm | 0.0561 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.1107 | mm | 0.121 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.2828 | mm | 0.0743 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 41.6546 | mm | 0.333 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.8456 | mm | 0.0468 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.8834 | mm | 0.0311 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 7.0593 | mm | 0.0565 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 7.8799 | mm | 0.0315 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.75 deg | 3.625 | mm | 0.0725 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 3.82053): the printed height may be that of the image sensor,
  or a rounded field angle.
