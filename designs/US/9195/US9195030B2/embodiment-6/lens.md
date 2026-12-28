# Miniature camera lens, 6 elements, 3.35 mm, f/1.95

- lens: US9195030B2/embodiment-6
- source: US9195030B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 1.95
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
3.35 mm at f/1.95, with a half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop |
| 2 | 1.522 | 0.351 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.841 | 0.158 | air | asphere |
| 4 | 1.861 | 0.38 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.674 | 0.082 | air | asphere |
| 6 | 16.606 | 0.368 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.256 | 0.153 | air | asphere |
| 8 | -1.101 | 0.559 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.866 | 0.093 | air | asphere |
| 10 | 1.946 | 0.647 | 1.544 / 55.9 | element 5, asphere |
| 11 | 8.214 | 0.583 | air | asphere |
| 12 | 3.936 | 0.406 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.308 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0636 | -5.3137E-02 | -1.1947E-01 | 7.4113E-01 | -2.0443E+00 | 2.4993E+00 | -1.2164E+00 | 0 |
| 3 | 1.3764 | -1.6373E-01 | 7.6924E-02 | 6.4667E-02 | -7.0993E-01 | 1.076E+00 | -8.1307E-01 | 0 |
| 4 | -8.481 | -4.4736E-02 | -9.6572E-02 | -3.9059E-01 | 1.1305E+00 | -2.1312E+00 | 1.1122E+00 | 0 |
| 5 | -18.723 | -1.1712E-01 | -6.1151E-01 | 8.5487E-01 | -1.8442E+00 | 2.7184E+00 | -1.3353E+00 | 0 |
| 6 | -27.062 | -1.4025E-01 | -2.3938E-01 | -6.6743E-01 | 1.5183E+00 | -3.0014E-01 | -4.2626E-01 | 0 |
| 7 | -1.7521 | -8.8506E-02 | -2.0951E-01 | -5.0684E-02 | 1.0855E+00 | -1.5281E+00 | 7.1657E-01 | 0 |
| 8 | -0.58361 | 1.213E-01 | -3.657E-01 | 9.6449E-01 | -1.2184E+00 | 8.9773E-01 | -2.5801E-01 | 0 |
| 9 | 1.9753 | -1.5757E-01 | 3.6917E-01 | -3.971E-01 | 3.4027E-01 | -1.5538E-01 | 2.727E-02 | 0 |
| 10 | -18.087 | -5.8618E-03 | -5.3021E-02 | 4.6976E-02 | -2.1002E-02 | 2.3981E-03 | 1.0468E-03 | -3.6211E-04 |
| 11 | -2.8489 | 4.326E-02 | -8.9283E-02 | 6.3417E-02 | -2.5195E-02 | 5.5337E-03 | -6.1475E-04 | 2.3855E-05 |
| 12 | -12.53 | -3.2015E-01 | 2.3995E-01 | -1.3859E-01 | 5.2729E-02 | -1.1548E-02 | 1.3241E-03 | -6.2599E-05 |
| 13 | -5.9753 | -1.5457E-01 | 1.0814E-01 | -5.3669E-02 | 1.7059E-02 | -3.4008E-03 | 3.7754E-04 | -1.7422E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.62 | mm | 0.093 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.45 | mm | 0.0516 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.68 | mm | 0.0294 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
