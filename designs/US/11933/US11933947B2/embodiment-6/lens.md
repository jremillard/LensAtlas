# Miniature camera lens, 8 elements, 5.29 mm, f/1.44

- lens: US11933947B2/embodiment-6
- source: US11933947B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.29
- f_number: 1.44
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal length
is 5.29 mm at f/1.44, with a half field of 23.4 degrees.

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
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.875 | 0.98 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.487 | 0.03 | air | asphere |
| 3 | 3.167 | 0.758 | 1.545 / 56.1 | element 2, asphere |
| 4 | -28.233 | 0.056 | air | asphere |
| 5 | infinity | 0.016 | air | stop |
| 6 | 8.835 | 0.16 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.032 | 0.247 | air | asphere |
| 8 | 6.128 | 0.2 | 1.639 / 23.5 | element 4, asphere |
| 9 | 3.033 | 0.44 | air | asphere |
| 10 | 4.67 | 0.174 | 1.65 / 21.5 | element 5, asphere |
| 11 | 7.514 | 0.15 | air | asphere |
| 12 | 86.072 | 0.283 | 1.672 / 18.8 | element 6, asphere |
| 13 | -63.851 | 0.653 | air | asphere |
| 14 | 1.983 | 0.25 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.108 | 0.228 | air | asphere |
| 16 | -77.715 | 0.441 | 1.688 / 18.7 | element 8, asphere |
| 17 | -21.842 | 0.2 | air | asphere |
| 18 | infinity | 0.11 | 1.517 / 64.2 |  |
| 19 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.29987 | -9.0393E-03 | 1.4943E-02 | -9.54E-03 | 3.1104E-03 | -3.9413E-04 | 0 | 0 |
| 2 | -0.28667 | -3.5745E-03 | 6.768E-03 | -3.1125E-03 | 4.0788E-04 | 0 | 0 | 0 |
| 3 | 0.16017 | -2.7682E-03 | 5.3631E-03 | -2.3768E-03 | 2.41E-04 | 0 | 0 | 0 |
| 4 | 89.94 | -1.1569E-02 | 3.2951E-02 | -2.5115E-02 | 9.5283E-03 | -1.8658E-03 | 1.4868E-04 | 0 |
| 6 | -16.056 | -1.1218E-01 | 2.2318E-01 | -2.3558E-01 | 1.3957E-01 | -4.1536E-02 | 4.9452E-03 | 0 |
| 7 | -7.6812 | -6.9545E-02 | 3.0679E-01 | -4.3066E-01 | 3.5646E-01 | -1.7387E-01 | 4.419E-02 | 0 |
| 8 | -13.391 | -4.9793E-02 | 2.132E-01 | -3.2457E-01 | 2.0937E-01 | -5.4262E-02 | 5.9311E-03 | 0 |
| 9 | 2.0407 | -7.0119E-02 | 7.4146E-02 | -1.3825E-02 | -2.3542E-01 | 3.2231E-01 | -1.6462E-01 | 2.9398E-02 |
| 10 | -11.843 | -7.5137E-02 | -8.9966E-02 | 1.2466E-01 | -2.1807E-01 | 4.1894E-02 | 1.3178E-01 | -6.8777E-02 |
| 11 | -42.685 | -1.4123E-01 | 3.23E-01 | -6.2816E-01 | 6.0871E-01 | -2.9492E-01 | 6.9447E-02 | -6.3802E-03 |
| 12 | -50 | -1.031E-01 | 1.657E-01 | -7.2489E-02 | 6.3589E-03 | 4.0891E-03 | -9.6065E-04 | 0 |
| 13 | 78.245 | -9.5361E-02 | 1.1258E-01 | -6.3377E-02 | 2.3809E-02 | -4.6356E-03 | 2.9119E-04 | 0 |
| 14 | -10.796 | -3.1062E-01 | -1.9264E-02 | 1.7837E-01 | -1.0037E-01 | 1.6696E-02 | 1.7146E-03 | -5.4247E-04 |
| 15 | -4.682 | -2.7419E-01 | 1.2752E-01 | -2.2808E-02 | -3.2557E-03 | 1.6441E-03 | -2.1007E-04 | 1.079E-05 |
| 16 | 58.009 | -3.3896E-01 | 5.2119E-01 | -3.7993E-01 | 1.5597E-01 | -3.7626E-02 | 5.1899E-03 | -3.6618E-04 |
| 17 | 83.614 | -4.5239E-01 | 5.5455E-01 | -3.0923E-01 | 8.6629E-02 | -9.699E-03 | -6.5805E-04 | 2.5956E-04 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |
| 15 | 0 |
| 16 | 9.577E-06 |
| 17 | -1.7478E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.29 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.27 | mm | 0.0422 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.98 | mm | 0.0558 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.65 | mm | 0.0772 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.53 | mm | 0.148 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 54.59 | mm | 0.437 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.13 | mm | 0.041 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 44.02 | mm | 0.352 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.4 deg | 2.38 | mm | 0.0476 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
