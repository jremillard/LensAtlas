# Miniature camera lens, 7 elements, 3.92 mm, f/1.44

- lens: US10444471B2/embodiment-7
- source: US10444471B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 1.44
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.92 mm at f/1.44, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.56 | air | stop |
| 2 | 1.808 | 0.806 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.239 | 0.139 | air | asphere |
| 4 | 2.32 | 0.225 | 1.669 / 19.5 | element 2, asphere |
| 5 | 2.058 | 0.197 | air | asphere |
| 6 | infinity | 0.107 | air |  |
| 7 | 7.89 | 0.469 | 1.544 / 56 | element 3, asphere |
| 8 | -4.429 | 0.035 | air | asphere |
| 9 | -4.312 | 0.27 | 1.669 / 19.5 | element 4, asphere |
| 10 | 29.77 | 0.228 | air | asphere |
| 11 | 4.954 | 0.304 | 1.669 / 19.5 | element 5, asphere |
| 12 | 2.096 | 0.077 | air | asphere |
| 13 | 2.383 | 0.484 | 1.639 / 23.5 | element 6, asphere |
| 14 | -2.249 | 0.245 | air | asphere |
| 15 | 48.176 | 0.34 | 1.584 / 28.2 | element 7, asphere |
| 16 | 1.306 | 0.4 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0159 | 2.1848E-02 | -1.6048E-02 | 4.3318E-02 | -4.821E-02 | 2.5967E-02 | -5.6994E-03 | 0 |
| 3 | -28.585 | -1.0209E-01 | 1.3975E-01 | -1.3436E-01 | 8.4958E-02 | -3.2516E-02 | 5.0441E-03 | 0 |
| 4 | -4.9104 | -2.587E-01 | 2.412E-01 | -1.414E-01 | 8.5647E-02 | -4.591E-02 | 1.1567E-02 | 0 |
| 5 | -6.8794 | -1.3775E-01 | 1.4557E-01 | -1.4234E-01 | 1.8637E-01 | -1.4328E-01 | 4.2327E-02 | 0 |
| 7 | 36.709 | -4.2867E-02 | -6.6918E-02 | 5.8656E-02 | -1.025E-01 | 7.3853E-02 | -2.1354E-02 | 0 |
| 8 | -11.783 | 1.423E-01 | -8.5812E-01 | 1.7547E+00 | -1.9618E+00 | 1.0898E+00 | -2.3707E-01 | 0 |
| 9 | 4.818 | 1.0383E-01 | -7.144E-01 | 1.4665E+00 | -1.4092E+00 | 5.4601E-01 | 1.5713E-02 | -4.3769E-02 |
| 10 | 0 | -5.4918E-02 | -9.442E-02 | 1.6461E-01 | -9.6119E-02 | 4.0024E-03 | 8.1313E-03 | 0 |
| 11 | 4.1643 | -2.5693E-01 | 4.6403E-01 | -7.0368E-01 | 6.056E-01 | -2.8969E-01 | 6.5483E-02 | -4.7373E-03 |
| 12 | -9.0454 | -3.5064E-01 | 4.2418E-01 | -5.0627E-01 | 3.5973E-01 | -1.3773E-01 | 2.7092E-02 | -2.1737E-03 |
| 13 | 0.0099022 | -6.3406E-02 | -1.1293E-01 | 2.0034E-01 | -2.7104E-01 | 1.7606E-01 | -5.6172E-02 | 8.5885E-03 |
| 14 | -26.688 | 9.687E-02 | -2.7847E-02 | -4.3097E-02 | 1.2654E-02 | 8.4069E-03 | -4.8906E-03 | 8.9315E-04 |
| 15 | -62.843 | -2.9625E-01 | 7.8742E-02 | 4.9195E-02 | -3.6874E-02 | 1.0862E-02 | -1.814E-03 | 1.8337E-04 |
| 16 | -7.7941 | -2.1059E-01 | 1.497E-01 | -7.704E-02 | 2.7206E-02 | -6.3081E-03 | 9.1389E-04 | -7.7459E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | -4.6651E-04 | -7.9672E-06 |
| 14 | -5.5293E-05 | -2.09E-07 |
| 15 | -1.0737E-05 | 2.8588E-07 |
| 16 | 3.4147E-06 | -5.8205E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.18 | mm | 0.0414 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -41.45 | mm | 0.332 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.29 | mm | 0.0423 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.67 | mm | 0.0454 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
