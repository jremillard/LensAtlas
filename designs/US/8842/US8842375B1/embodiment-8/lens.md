# Miniature camera lens, 5 elements, 3.86 mm, f/2.45

- lens: US8842375B1/embodiment-8
- source: US8842375B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.45
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.86 mm at f/2.45, with a half field of
38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.474 | 0.405 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.156 | 0.333 | air | asphere |
| 4 | 2.883 | 0.256 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.919 | 0.221 | air | asphere |
| 6 | 61.636 | 0.516 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.011 | 0.302 | air | asphere |
| 8 | -0.82 | 0.354 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.196 | 0.077 | air | asphere |
| 10 | 1.537 | 0.761 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.442 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.1039 | 1.3169E-01 | -3.5131E-03 | 1.9582E-02 | -2.2091E-02 | 7.0521E-02 | -4.7889E-02 | 0 |
| 3 | -2.1903 | -1.6798E-02 | -1.7494E-02 | 1.334E-01 | -3.1055E-01 | 3.2614E-01 | -1.7796E-01 | 0 |
| 4 | -27.605 | -9.7025E-02 | -1.5613E-01 | -2.3955E-02 | 2.1884E-01 | -2.7967E-01 | 6.4919E-02 | 0 |
| 5 | 2.2888 | -2.3383E-01 | 1.027E-01 | -3.3504E-01 | 5.3998E-01 | -4.6491E-01 | 1.4076E-01 | 0 |
| 6 | -1 | -3.2373E-02 | -1.9311E-03 | 1.2526E-01 | -1.1771E-01 | 4.1325E-02 | -1.0924E-02 | 0 |
| 7 | -5.3261 | -1.0526E-01 | -1.4719E-01 | 4.2552E-01 | -2.3189E-01 | 3.2497E-02 | 1.4157E-03 | 0 |
| 8 | -3.4801 | -1.8552E-02 | -6.1998E-01 | 1.5232E+00 | -1.3455E+00 | 5.4985E-01 | -8.8694E-02 | 0 |
| 9 | -7.1955 | -3.5549E-01 | 3.1711E-01 | -1.4436E-01 | 8.63E-02 | -3.6066E-02 | 5.3772E-03 | 0 |
| 10 | -2.9183 | -4.0908E-01 | 2.7593E-01 | -1.5049E-01 | 5.3105E-02 | -9.0896E-03 | 4.9528E-04 | 1.5477E-05 |
| 11 | -0.61296 | -2.7427E-01 | 1.1602E-01 | -4.3203E-02 | 1.0616E-02 | -1.684E-03 | 1.5558E-04 | -7.0401E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.68 | mm | 0.0374 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.86 | mm | 0.0789 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.68 | mm | 0.0294 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.4 | mm | 0.0512 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 24.29 | mm | 0.194 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
