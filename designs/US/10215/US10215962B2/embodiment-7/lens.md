# Wide-angle lens, 7 elements, 0.65 mm, f/1.8

- lens: US10215962B2/embodiment-7
- source: US10215962B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.65
- f_number: 1.8
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal length
is 0.65 mm at f/1.8, with a half field of 95 degrees.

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
- Half field: 95.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.82 | 0.604 | 1.545 / 56.1 | element 1, asphere |
| 2 | 0.855 | 2.294 | air | asphere |
| 3 | -12.89 | 1.226 | 1.66 / 20.4 | element 2, asphere |
| 4 | -2.906 | 0.333 | air | asphere |
| 5 | -1.753 | 1.5 | 1.639 / 23.5 | element 3, asphere |
| 6 | -1.354 | 0.315 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 10.281 | 1.072 | 1.544 / 56 | element 4, asphere |
| 9 | -0.979 | 0.032 | 1.485 / 53.2 | element 5, asphere |
| 10 | -0.875 | 0.5 | 1.66 / 20.4 | element 6, asphere |
| 11 | -35.47 | 0.087 | air | asphere |
| 12 | 2.619 | 1.182 | 1.534 / 55.9 | element 7, asphere |
| 13 | -1.9 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1316 | -5.8124E-03 | 3.3906E-04 | -8.3241E-06 | 7.8629E-08 | 0 | 0 | 0 |
| 2 | -1.0085 | 5.1329E-02 | 3.224E-03 | -1.3038E-03 | 0 | 0 | 0 | 0 |
| 3 | 54.835 | -4.037E-02 | -5.342E-03 | -6.9361E-03 | 8.1489E-03 | -1.5071E-03 | -5.2374E-06 | 0 |
| 4 | -0.18918 | 4.4426E-02 | -4.5031E-02 | 7.1415E-02 | -4.5405E-02 | 1.4756E-02 | -7.1921E-04 | 0 |
| 5 | -7.8496 | -4.9244E-02 | 7.4166E-02 | -5.8039E-02 | 2.3425E-02 | -9.13E-03 | 0 | 0 |
| 6 | -5.9871 | -8.4408E-02 | 8.457E-02 | -9.8428E-02 | 5.6885E-02 | -1.3259E-02 | 0 | 0 |
| 8 | -46.635 | 2.5004E-01 | -3.6939E-01 | 4.4036E-01 | -2.2663E-01 | -5.3587E-02 | 0 | 0 |
| 9 | -0.19802 | -3.3524E-01 | -1.0698E+00 | 7.2658E+00 | -1.524E+01 | 1.8121E+01 | -9.5885E+00 | 0 |
| 10 | -0.90839 | -4.9383E-02 | -5.1689E-02 | 1.669E-01 | -1.9815E-01 | 7.7681E-02 | -1.2843E-02 | 0 |
| 11 | -85.547 | 1.16E-01 | -1.9093E-01 | 1.1376E-01 | -4.731E-02 | 1.6454E-02 | -2.6557E-03 | 1.8197E-04 |
| 12 | -3.7914 | 6.6103E-02 | -2.0784E-01 | 2.7584E-01 | -2.675E-01 | 1.6331E-01 | -5.5997E-02 | 8.2917E-03 |
| 13 | -1.6682 | 9.6761E-03 | -5.1272E-02 | 7.906E-02 | -7.8897E-02 | 4.5156E-02 | -1.4059E-02 | 1.8985E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.65 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.42 | mm | 0.0434 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.78 | mm | 0.0302 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
