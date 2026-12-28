# Camera lens, 5 elements, 10.33 mm, f/1.38

- lens: US9341820B2/embodiment-6
- source: US9341820B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.33
- f_number: 1.38
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.33 mm at f/1.38, with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.597 | 2.677 | 1.544 / 55.9 | element 1, asphere |
| 2 | -24.409 | 0.414 | air | asphere |
| 3 | infinity | 0.703 | air | stop |
| 4 | -3.469 | 0.7 | 1.639 / 23.5 | element 2, asphere |
| 5 | 21.163 | 0.4 | air | asphere |
| 6 | -32.819 | 1.016 | 1.639 / 23.5 | element 3, asphere |
| 7 | -4.956 | 0.05 | air | asphere |
| 8 | 3.102 | 1.207 | 1.639 / 23.5 | element 4, asphere |
| 9 | 1.953 | 0.208 | air | asphere |
| 10 | 2.668 | 1.564 | 1.544 / 55.9 | element 5, asphere |
| 11 | 8.145 | 0.65 | air | asphere |
| 12 | infinity | 5.5 | 1.517 / 64.2 |  |
| 13 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.16983 | 3.492E-05 | 3.2729E-05 | -9.0979E-06 | 6.2626E-07 | -3.0411E-08 | 0 | 0 |
| 2 | 18.242 | 4.7287E-03 | -1.6952E-04 | -3.7961E-05 | 3.0663E-06 | -7.2076E-08 | 0 | 0 |
| 4 | -8.1099 | 1.0749E-02 | -1.4177E-03 | -3.9336E-05 | 1.9132E-05 | -1.3255E-06 | 3.0122E-08 | 0 |
| 5 | 19.319 | -5.88E-03 | 2.9835E-03 | -7.9681E-04 | 9.2219E-05 | -4.722E-06 | 8.7015E-08 | 0 |
| 6 | 17.897 | -2.7463E-02 | 8.3192E-03 | -1.2348E-03 | 1.047E-04 | -4.6266E-06 | 8.3084E-08 | 0 |
| 7 | -8.5776 | -9.5772E-03 | 3.0089E-03 | -4.9321E-04 | 6.8686E-05 | -6.8182E-06 | 3.6689E-07 | -7.6112E-09 |
| 8 | -2.2888 | 1.9796E-03 | -1.8896E-03 | 5.4036E-04 | -9.6698E-05 | 7.6031E-06 | -2.1938E-07 | 0 |
| 9 | -3.2392 | 2.9846E-02 | -1.9276E-02 | 6.7816E-03 | -1.4732E-03 | 1.8905E-04 | -1.3081E-05 | 3.7339E-07 |
| 10 | -7.7028 | 4.5261E-02 | -2.3257E-02 | 6.9084E-03 | -1.2935E-03 | 1.5095E-04 | -9.7778E-06 | 2.6072E-07 |
| 11 | -90 | 1.7303E-02 | -8.5626E-03 | 2.5589E-03 | -5.0238E-04 | 6.3036E-05 | -4.3358E-06 | 1.1807E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.33 | mm | 0.0413 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.64 | mm | 0.0691 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.01 | mm | 0.0721 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.98 | mm | 0.112 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.63 | mm | 0.053 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
