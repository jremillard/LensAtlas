# Miniature camera lens, 6 elements, 3.18 mm, f/1.9

- lens: US11156803B2/embodiment-6
- source: US11156803B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.18
- f_number: 1.9
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.18 mm at f/1.9, with a half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.333 | air | stop |
| 2 | 1.186 | 0.561 | 1.518 / 63.5 | element 1, asphere |
| 3 | 4.78 | 0.037 | air | asphere |
| 4 | 7.343 | 0.18 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.469 | 0.179 | air | asphere |
| 6 | infinity | 0.107 | air |  |
| 7 | 19.287 | 0.281 | 1.544 / 56 | element 3, asphere |
| 8 | -200 | 0.214 | air | asphere |
| 9 | -19.833 | 0.26 | 1.582 / 30.2 | element 4, asphere |
| 10 | 3.938 | 0.161 | air | asphere |
| 11 | 1.428 | 0.516 | 1.544 / 56 | element 5, asphere |
| 12 | 113.336 | 0.59 | air | asphere |
| 13 | -1.01 | 0.27 | 1.534 / 55.9 | element 6, asphere |
| 14 | -7.675 | 0.15 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.48264 | -3.5412E-02 | -6.4142E-02 | 2.9336E-01 | -1.2053E+00 | 1.8687E+00 | -1.2671E+00 | 0 |
| 3 | -3.6342 | -2.2834E-01 | 3.6452E-01 | -2.7944E-01 | 1.3477E-01 | -4.8186E-01 | 3.3118E-01 | 0 |
| 4 | 35.089 | -2.489E-01 | 6.6087E-01 | -5.6384E-01 | 1.4605E-01 | 1.5104E-01 | 0 | 0 |
| 5 | -21.075 | 2.5364E-02 | 4.7561E-01 | -9.6805E-01 | 2.931E+00 | -5.362E+00 | 4.9403E+00 | 0 |
| 7 | -83.374 | -1.8195E-01 | -1.0353E-01 | -8.5883E-01 | 4.1966E+00 | -9.2813E+00 | 7.6222E+00 | 0 |
| 8 | -90 | -2.3515E-02 | -1.5852E+00 | 8.8592E+00 | -3.2985E+01 | 7.4152E+01 | -9.8581E+01 | 7.1121E+01 |
| 9 | -45.75 | -2.7716E-01 | 4.1658E-01 | -5.4285E-01 | -8.777E-02 | 7.9766E-01 | -6.2308E-01 | 1.5557E-01 |
| 10 | -5.4511 | -7.9969E-01 | 1.5716E+00 | -2.5065E+00 | 2.8486E+00 | -2.0197E+00 | 8.4686E-01 | -1.9362E-01 |
| 11 | -7.4176 | -2.7044E-01 | 3.1379E-01 | -4.2169E-01 | 4.4338E-01 | -3.5994E-01 | 1.984E-01 | -6.5546E-02 |
| 12 | 0 | 3.1123E-02 | -2.5338E-01 | 4.4735E-01 | -4.0966E-01 | 2.2137E-01 | -7.3818E-02 | 1.4918E-02 |
| 13 | -3.1233 | -2.5424E-01 | 1.8586E-01 | 7.794E-02 | -1.4298E-01 | 7.3207E-02 | -1.9566E-02 | 2.9631E-03 |
| 14 | -90 | -1.208E-01 | 1.1559E-01 | -5.6969E-02 | 1.2524E-02 | -1.7807E-04 | -6.3238E-04 | 1.7114E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -2.1049E+01 | 0 |
| 9 | 0 | 0 |
| 10 | 1.8701E-02 | 0 |
| 11 | 1.1565E-02 | -8.372E-04 |
| 12 | -1.6747E-03 | 8.0323E-05 |
| 13 | -2.4165E-04 | 8.2766E-06 |
| 14 | -1.9878E-05 | 8.8344E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.18 | mm | 0.0127 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.15 | mm | 0.0812 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.35 | mm | 0.259 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.62 | mm | 0.045 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
