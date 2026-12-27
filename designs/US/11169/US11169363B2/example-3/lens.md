# Miniature camera lens, 7 elements, 4.25 mm, f/1.48

- lens: US11169363B2/example-3
- source: US11169363B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 1.48
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 7
elements and 14 aspheric surfaces. The focal length is 4.25 mm at f/1.48, with a half field of 37.2
degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.826 | 0.24 | 1.65 / 21.54 | element 1, asphere |
| 2 | 1.5053 | 0.336 | air | asphere |
| 3 | infinity | -0.3 | air | stop |
| 4 | 1.7413 | 0.8596 | 1.544 / 55.57 | element 2, asphere |
| 5 | 59.7949 | 0.0565 | air | asphere |
| 6 | 6.9209 | 0.24 | 1.671 / 19.24 | element 3, asphere |
| 7 | 4.225 | 0.25 | air | asphere |
| 8 | infinity | 0.265 | air |  |
| 9 | 4.6022 | 0.24 | 1.671 / 19.24 | element 4, asphere |
| 10 | 4.7826 | 0.2342 | air | asphere |
| 11 | -2.5582 | 0.5006 | 1.544 / 55.57 | element 5, asphere |
| 12 | -1.7368 | 0.0215 | air | asphere |
| 13 | 2.928 | 0.3904 | 1.65 / 21.54 | element 6, asphere |
| 14 | 3.1159 | 0.6441 | air | asphere |
| 15 | 9.3164 | 0.3656 | 1.584 / 30.1 | element 7, asphere |
| 16 | 2.0114 | 0.5 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.2183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.169698 | -2.916211E-02 | -2.642815E-02 | 2.956082E-02 | -2.854403E-02 | 1.124099E-02 | -1.508383E-03 | 0 |
| 2 | -1.447774 | -5.084594E-02 | -4.469231E-02 | 6.548798E-02 | -5.418029E-02 | 2.031199E-02 | -2.761904E-03 | 0 |
| 4 | -0.5374961 | -2.316704E-02 | -3.237595E-02 | 5.71901E-02 | -2.799258E-02 | 5.027833E-03 | 0 | 0 |
| 5 | -90 | -1.460024E-01 | 1.875426E-01 | -1.177523E-01 | 4.221726E-02 | -7.536024E-03 | 4.573189E-04 | 0 |
| 6 | -90 | -1.744514E-01 | 2.740683E-01 | -1.78973E-01 | 3.773573E-02 | 1.349325E-02 | -5.54777E-03 | 0 |
| 7 | -76.29088 | 1.897558E-02 | 3.74699E-03 | 7.62123E-02 | -9.84516E-02 | 5.042907E-02 | -6.301311E-03 | 0 |
| 9 | -2.606205 | -1.504916E-01 | 1.241283E-01 | -2.238839E-01 | 1.855278E-01 | -7.715605E-02 | 6.318477E-03 | 4.557865E-03 |
| 10 | -0.2917419 | -1.258073E-01 | 6.383375E-02 | -6.311258E-02 | -4.19404E-03 | 3.405163E-02 | -1.844734E-02 | 3.489137E-03 |
| 11 | -12.12163 | -8.121662E-02 | 7.875334E-02 | -8.252795E-02 | 4.541785E-02 | -8.604213E-03 | 0 | 0 |
| 12 | -1.102151 | -1.039058E-01 | 2.199992E-01 | -3.423132E-01 | 3.051581E-01 | -1.518781E-01 | 4.032205E-02 | -4.410437E-03 |
| 13 | -37.80939 | 3.074194E-02 | -9.459426E-02 | 6.833563E-02 | -2.67567E-02 | 4.465118E-03 | -1.874998E-04 | -5.948036E-06 |
| 14 | -27.21313 | 1.299202E-02 | -7.435829E-02 | 5.765327E-02 | -2.4777E-02 | 5.722519E-03 | -6.632303E-04 | 3.05757E-05 |
| 15 | 1.588483 | -2.52305E-01 | 1.01928E-01 | -3.23903E-02 | 8.8401E-03 | -1.584331E-03 | 1.551362E-04 | -6.346097E-06 |
| 16 | -8.126166 | -1.454662E-01 | 6.81018E-02 | -2.297676E-02 | 5.105256E-03 | -6.834556E-04 | 4.89369E-05 | -1.429997E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 12 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 3.28 | mm | 0.0656 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.926629). The patent means something else, or the number was misread.
