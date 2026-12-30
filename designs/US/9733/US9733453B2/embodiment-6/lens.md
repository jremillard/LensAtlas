# Miniature camera lens, 6 elements, 4.96 mm, f/2.25

- lens: US9733453B2/embodiment-6
- source: US9733453B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.96
- f_number: 2.25
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.96 mm at f/2.25, with a half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.977 | 0.798 | 1.544 / 55.9 | element 1, asphere |
| 2 | 210.602 | 0.103 | air | asphere |
| 3 | infinity | -0.053 | air | stop |
| 4 | 3.521 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.831 | 0.368 | air | asphere |
| 6 | 76.853 | 0.354 | 1.639 / 23.5 | element 3, asphere |
| 7 | 24.745 | 0.335 | air | asphere |
| 8 | 5.468 | 0.602 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1331.867 | 0.5 | air | asphere |
| 10 | -1.216 | 0.349 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.638 | 0.133 | air | asphere |
| 12 | 1.457 | 0.75 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.386 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.13178 | 1.9976E-03 | 1.197E-03 | -2.3814E-03 | 4.5295E-04 | 3.7042E-04 | -2.8191E-04 | 0 |
| 2 | -30 | -3.9903E-03 | 1.1594E-02 | -1.8666E-02 | 1.7439E-02 | -9.1321E-03 | 1.8818E-03 | 0 |
| 4 | 2.7885 | -7.8085E-02 | 4.5122E-02 | -1.9062E-02 | -4.8633E-03 | 1.6287E-02 | -7.5118E-03 | 0 |
| 5 | -4.2812 | 1.3621E-02 | 8.7693E-03 | 1.3198E-02 | -1.9415E-02 | 1.5726E-02 | -2.0368E-03 | 0 |
| 6 | -30 | -3.6605E-02 | -9.1585E-03 | 3.491E-02 | -4.2167E-02 | 2.5755E-02 | 0 | 0 |
| 7 | 3 | -6.5302E-02 | 1.3803E-02 | -2.0024E-03 | 6.8109E-04 | 4.5403E-03 | 0 | 0 |
| 8 | 3 | -5.1424E-02 | -7.7752E-03 | -1.0724E-03 | -3.7094E-04 | -1.9258E-04 | 1.2504E-03 | -4.1406E-04 |
| 9 | -1 | 1.0582E-03 | -1.8216E-02 | 8.6852E-04 | 1.5993E-03 | -7.6727E-04 | 1.0091E-04 | 0 |
| 10 | -7.0246 | -3.1688E-02 | -1.5626E-02 | 1.6227E-02 | -3.8885E-03 | 3.2471E-05 | 9.0588E-05 | -6.2844E-06 |
| 11 | -0.45586 | 4.9501E-02 | -1.8563E-02 | 5.7093E-03 | 1.3704E-03 | -1.9421E-04 | -1.2685E-04 | 2.0624E-05 |
| 12 | -7.0986 | -9.0946E-02 | 3.5626E-02 | -1.3815E-02 | 3.749E-03 | -6.5823E-04 | 7.008E-05 | -3.3853E-06 |
| 13 | -4.8321 | -4.8811E-02 | 1.3595E-02 | -3.3652E-03 | 5.1738E-04 | -5.1433E-05 | 3.0162E-06 | -7.6161E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.0198 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.22 | mm | 0.0498 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57.26 | mm | 0.458 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.01 | mm | 0.0801 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.24 | mm | 0.0979 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.85 | mm | 0.159 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 5, 6, 9,
  10, 11 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
