# Camera lens, 7 elements, 7.79 mm, f/1.6

- lens: US9961244B2/embodiment-5
- source: US9961244B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.79
- f_number: 1.6
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing system, image
capturing device and electronic device". It has 7 elements and 4 aspheric surfaces. The focal length
is 7.79 mm at f/1.6, with a half field of 20.8 degrees.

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
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.709 / 38.7 | element 1 |
| 2 | 7.956 | 2.107 | air |  |
| 3 | 15.311 | 2.067 | 1.804 / 46.6 | element 2 |
| 4 | -36.177 | 0.88 | air |  |
| 5 | infinity | -0.78 | air | stop |
| 6 | 6.059 | 2.35 | 1.785 / 48.3 | element 3 |
| 7 | -101.67 | 1.245 | air |  |
| 8 | -13.5 | 0.8 | 1.761 / 26.8 | element 4 |
| 9 | 5.008 | 1.148 | air |  |
| 10 | 5.707 | 3.408 | 1.729 / 54.7 | element 5 |
| 11 | -8.095 | 0.1 | air |  |
| 12 | -15.705 | 0.8 | 1.639 / 23.5 | element 6, asphere |
| 13 | 20.122 | 0.675 | air | asphere |
| 14 | 3.524 | 0.8 | 1.639 / 23.5 | element 7, asphere |
| 15 | 3.397 | 1 | air | asphere |
| 16 | infinity | 0.7 | 1.517 / 64.2 |  |
| 17 | infinity | 0.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 22.516 | 2.5315E-03 | -6.6091E-04 | 6.7945E-05 | -3.3848E-06 | -1.442E-07 | 1.8645E-08 |
| 13 | 36.872 | -2.3104E-03 | 4.937E-04 | -1.0403E-04 | 1.1268E-05 | -7.3728E-07 | 6.9715E-20 |
| 14 | -3.8895 | -1.1743E-02 | -1.8341E-04 | 1.0484E-05 | -8.8605E-07 | 4.0054E-15 | 4.6237E-17 |
| 15 | -0.046134 | -2.2728E-02 | 4.5498E-04 | -2.2112E-05 | 4.2558E-07 | -1.7198E-17 | -1.7669E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.79 | mm | 0.0312 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.22 | mm | 0.0898 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.62 | mm | 0.109 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.35 | mm | 0.0588 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.13 | mm | 0.041 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.68 | mm | 0.109 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 101.37 | mm | 0.811 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
