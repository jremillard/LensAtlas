# Miniature camera lens, 5 elements, 4.36 mm, f/2.5

- lens: US9310587B2/embodiment-8
- source: US9310587B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 2.5
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.36 mm at f/2.5, with a half field of 41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.088 | air | stop |
| 2 | -76.171 | 0.91 | 1.548 / 45.7 | element 1, asphere |
| 3 | -1.454 | 0.106 | air | asphere |
| 4 | -9.135 | 0.256 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.868 | 0.435 | air | asphere |
| 6 | -6.694 | 0.566 | 1.535 / 56.3 | element 3, asphere |
| 7 | -8.409 | 0.485 | air | asphere |
| 8 | -0.772 | 0.33 | 1.583 / 30.2 | element 4, asphere |
| 9 | -1.017 | 0.05 | air | asphere |
| 10 | 1.23 | 0.8 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.532 | 1.2 | air | asphere |
| 12 | infinity | 0.39 | 1.517 / 64.2 |  |
| 13 | infinity | 1.094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -8.434E-02 | -1.2416E-02 | -1.4523E-02 | -3.1299E-02 | -1.3918E-03 | -2.409E-03 | -3.516E-03 |
| 3 | -5.7707 | -1.3484E-01 | -3.9245E-03 | 2.8068E-02 | -2.5902E-02 | -1.7151E-02 | 2.8596E-02 | -1.13E-02 |
| 4 | 19.426 | 1.0049E-01 | -1.7832E-01 | 1.6035E-01 | -1.1823E-01 | 6.1569E-02 | -1.6853E-02 | 1.6218E-03 |
| 5 | -13.032 | 3.6964E-02 | -3.5234E-02 | -2.3998E-03 | -1.1517E-03 | 6.3657E-03 | -3.2647E-03 | 5.2449E-04 |
| 6 | -9.9341 | -3.3952E-02 | 4.2699E-02 | -4.0126E-02 | 3.6E-02 | -2.2464E-02 | 7.0217E-03 | -8.0346E-04 |
| 7 | 17.678 | -5.0537E-02 | 3.8403E-02 | -2.6393E-02 | 8.9427E-03 | -1.2126E-03 | -2.317E-04 | 8.7517E-05 |
| 8 | -2.1552 | 1.5993E-01 | -1.2584E-01 | 8.3263E-02 | -4.0406E-02 | 1.2522E-02 | -2.2101E-03 | 1.656E-04 |
| 9 | -1.4941 | 1.054E-01 | -4.8738E-02 | 2.363E-02 | -6.5393E-03 | 1.04E-03 | -7.892E-05 | -4.8867E-07 |
| 10 | -3.1281 | -1.5762E-02 | 4.0741E-03 | -3.1517E-03 | 1.1537E-03 | -2.3771E-04 | 2.6185E-05 | -1.1858E-06 |
| 11 | -2.762 | -1.0079E-02 | -1.8375E-03 | 7.4769E-04 | -1.4321E-04 | 1.4726E-05 | -7.2422E-07 | 1.0495E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.93 | mm | 0.0394 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -69.34 | mm | 0.555 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.91 | mm | 0.0873 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
