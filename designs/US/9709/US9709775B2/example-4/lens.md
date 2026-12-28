# Miniature camera lens, 6 elements, 3.105 mm, f/2.4

- lens: US9709775B2/example-4
- source: US9709775B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.105
- f_number: 2.4
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.105 mm at f/2.4, with a half field of 40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.129 | air | stop |
| 2 | 1.48099 | 0.481 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 4.94421 | 0.23 | air | asphere |
| 4 | 9.29797 | 0.262 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.19497 | 0.1 | air | asphere |
| 6 | 2.66541 | 0.394 | 1.54492 / 55.89 | element 3, asphere |
| 7 | 9.54136 | 0.244 | air | asphere |
| 8 | -5.96433 | 0.4 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -0.93455 | 0.1 | air | asphere |
| 10 | -2.59033 | 0.386 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -2.75829 | 0.109 | air | asphere |
| 12 | 3.57397 | 0.275 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.76071 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6826721 | -3.0420014E-02 | 2.2757069E-01 | -5.3704539E-01 | 1.3741545E+00 | -3.1072808E+00 | 4.5903344E+00 | -3.3798052E+00 |
| 3 | 4.9323098 | 2.5420361E-02 | -3.9399579E-01 | 1.1397057E+00 | -2.3521044E+00 | 1.5059811E+00 | 1.0583415E+00 | -2.0930058E+00 |
| 4 | 1.4946575 | 2.8762921E-02 | -7.1419203E-01 | 1.4823769E+00 | -4.2666602E+00 | 7.0222458E+00 | -6.0809649E+00 | 6.100025E-01 |
| 5 | -44.070224 | 4.6235341E-02 | -3.6060442E-01 | 2.2994838E+00 | -8.4585734E+00 | 1.5817045E+01 | -1.6687192E+01 | 9.145099E+00 |
| 6 | -17.395924 | -7.8594957E-02 | 3.3618018E-01 | -1.0874646E+00 | 1.8062409E+00 | -3.5503104E-01 | -2.4394766E+00 | 2.6508981E+00 |
| 7 | -29.156019 | -1.8181767E-01 | 1.3011575E+00 | -7.1381386E+00 | 2.1548138E+01 | -3.8898595E+01 | 4.1490311E+01 | -2.4201929E+01 |
| 8 | -38.630084 | 2.1928674E-02 | -4.2278662E-01 | 7.0833815E-01 | -2.1403138E-01 | -8.5207306E-02 | -1.2601141E-01 | 1.7612538E-02 |
| 9 | -3.5857888 | -1.3677978E-01 | 1.6262346E-01 | -5.4230016E-01 | 2.0620909E+00 | -3.3918067E+00 | 3.4541198E+00 | -1.9935105E+00 |
| 10 | -6.9858733 | -1.0363928E-01 | 2.9090961E-01 | 2.6484055E-02 | -2.8948681E-01 | -5.5901445E-02 | 1.3922337E-01 | 5.8223045E-02 |
| 11 | -51.000009 | -1.0697421E-01 | 4.5141069E-02 | 1.1969313E-02 | -1.8399287E-02 | -6.5145623E-03 | 1.1524681E-02 | -8.6265817E-04 |
| 12 | -12.787918 | -3.2223544E-01 | -2.5615398E-01 | 4.4277431E-01 | -8.5950022E-02 | -7.7588245E-02 | 3.952454E-02 | -5.4481564E-03 |
| 13 | -5.0539689 | -1.7516243E-01 | -8.7228759E-02 | 2.4665066E-01 | -1.5058826E-01 | 1.3916903E-02 | 2.1549325E-02 | -9.6268578E-03 |

| surface | A10 |
|---|---|
| 2 | 7.0092364E-01 |
| 3 | 5.7676159E-01 |
| 4 | 1.7517826E+00 |
| 5 | -1.8754609E+00 |
| 6 | -8.7790978E-01 |
| 7 | 5.9566435E+00 |
| 8 | 3.9483575E-02 |
| 9 | 4.6367046E-01 |
| 10 | -4.9757008E-02 |
| 11 | -7.9851941E-04 |
| 12 | -1.2011366E-05 |
| 13 | 1.3515955E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.105 | mm | 0.0124 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.961 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
