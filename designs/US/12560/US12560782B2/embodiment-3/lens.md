# Wide-angle lens, 7 elements, 4.503 mm, f/1.8

- lens: US12560782B2/embodiment-3
- source: US12560782B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.503
- f_number: 1.8
- half_field_deg: 50.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 4.503 mm at f/1.8, with a half field of
50.3 degrees.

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
- Half field: 50.295 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.1884 | 0.65 | 1.777 / 49.6 | element 1 |
| 2 | 4.5162 | 5.1326 | air |  |
| 3 | -3.2754 | 1.4695 | 1.722 / 30.7 | element 2, asphere |
| 4 | -6.1331 | 0.1 | air | asphere |
| 5 | 6.9693 | 2.5463 | 1.699 / 27.9 | element 3, asphere |
| 6 | -28.5661 | 0.5409 | air | asphere |
| 7 | -19.2482 | 0.8799 | 1.559 / 65.5 | element 4 |
| 8 | -10.0461 | 0 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 8.7504 | 2.8431 | 1.609 / 57.8 | element 5 |
| 11 | -4.4919 | 0.65 | 1.753 / 26.1 | element 6 |
| 12 | 7.6962 | 0.1 | air |  |
| 13 | 9.9616 | 1.5838 | 1.648 / 53.5 | element 7, asphere |
| 14 | -9.5299 | 2.7218 | air | asphere |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.4 | 1.519 / 64.2 |  |
| 18 | infinity | 3.6292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.37253 | 2.81547E-03 | -1.273E-04 | 1.4053E-06 | -7.30335E-08 |
| 4 | -2.5716 | 2.461E-03 | -2.23332E-05 | -1.41928E-06 | 0 |
| 5 | -0.268985 | -6.51837E-05 | 2.7552E-05 | -3.23353E-07 | 0 |
| 6 | -55.8542 | -8.20675E-05 | 5.79077E-05 | -7.82116E-07 | 0 |
| 13 | 0 | 3.68914E-04 | 3.20447E-05 | -1.32687E-07 | 0 |
| 14 | 0 | 1.04387E-03 | 3.14249E-05 | 1.64455E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.503 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.3336 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.4067 | mm | 0.0993 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.2538 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 36.3387 | mm | 0.291 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.3083 | mm | 0.0425 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.685 | mm | 0.0295 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 7.7607 | mm | 0.0621 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 7.701 | mm | 0.0308 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.295 deg | 3.625 | mm | 0.0725 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 3.82359): the printed height may be that of the image sensor,
  or a rounded field angle.
