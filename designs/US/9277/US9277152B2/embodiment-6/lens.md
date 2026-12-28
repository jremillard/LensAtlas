# Miniature camera lens, 6 elements, 2.98 mm, f/2.3

- lens: US9277152B2/embodiment-6
- source: US9277152B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.3
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.98 mm at f/2.3, with a half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.251 | 0.281 | 1.535 / 55.7 | element 1, asphere |
| 2 | 3.587 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 1.92 | 0.458 | 1.544 / 55.9 | element 2, asphere |
| 5 | -47.366 | 0.127 | air | asphere |
| 6 | 14 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 3.682 | 0.335 | air | asphere |
| 8 | -3.962 | 0.502 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.784 | 0.112 | air | asphere |
| 10 | 1.81 | 0.277 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.658 | 0.483 | air | asphere |
| 12 | 1.198 | 0.378 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.866 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.754 | -6.5366E-02 | 8.7473E-02 | -3.1709E-01 | 4.3445E-01 | -1.9446E-01 | 0 | 0 |
| 2 | -5.5784 | -4.1686E-01 | 7.2161E-01 | -1.3907E+00 | 2.1001E+00 | -1.3224E+00 | 0 | 0 |
| 4 | 1.7708 | -3.7484E-01 | 5.6231E-01 | -1.4004E+00 | 1.9458E+00 | -5.07E-02 | -1.7886E+00 | 0 |
| 5 | -10 | -2.7962E-01 | -3.3071E-02 | 2.3566E-01 | -5.4182E-01 | 1.7302E+00 | -1.8688E+00 | 0 |
| 6 | 1.7982 | -3.3752E-01 | 1.4108E-02 | 2.8236E-01 | 1.8125E-02 | 1.8507E-01 | -5.6184E-01 | 0 |
| 7 | -9.4973 | -9.7791E-02 | 3.2985E-02 | 1.0225E-01 | -1.3947E-01 | 4.8908E-02 | -2.2811E-02 | 0 |
| 8 | -1.4101 | 4.9693E-02 | -7.2682E-02 | 3.9459E-01 | -7.174E-01 | 6.0186E-01 | -2.0609E-01 | 0 |
| 9 | -8.8958 | -2.3671E-01 | 2.4951E-01 | -1.7026E-01 | 1.3116E-01 | -3.7729E-02 | -1.7371E-03 | 0 |
| 10 | -3.431 | 1.9715E-02 | -1.9563E-01 | 1.2981E-01 | -4.4703E-02 | 8.4443E-03 | -1.865E-03 | 0 |
| 11 | -2.2143 | 8.8476E-02 | -3.2422E-01 | 3.0264E-01 | -1.6991E-01 | 5.9357E-02 | -1.2046E-02 | 1.0754E-03 |
| 12 | -2.519 | -2.1773E-01 | 3.3994E-02 | 1.9692E-02 | -1.0466E-02 | 2.1763E-03 | -2.1471E-04 | 7.9916E-06 |
| 13 | -2.2267 | -2.0201E-01 | 1.0439E-01 | -4.3839E-02 | 1.2953E-02 | -2.3863E-03 | 2.4287E-04 | -1.0356E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 50.21 | mm | 0.402 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.88 | mm | 0.063 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.51 | mm | 0.0441 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -100.82 | mm | 0.807 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.69 | mm | 0.0775 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
