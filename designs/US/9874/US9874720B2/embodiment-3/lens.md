# Miniature camera lens, 5 elements, 3.88 mm, f/2.05

- lens: US9874720B2/embodiment-3
- source: US9874720B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.05
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.88 mm at f/2.05, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.275 | air | stop |
| 2 | 1.681 | 0.766 | 1.544 / 55.9 | element 1, asphere |
| 3 | -24.398 | 0.085 | air | asphere |
| 4 | 12.507 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.474 | 0.492 | air | asphere |
| 6 | 13.266 | 0.34 | 1.554 / 41.1 | element 3, asphere |
| 7 | -26.498 | 0.485 | air | asphere |
| 8 | 3.385 | 0.3 | 1.53 / 56 | element 4, asphere |
| 9 | 100 | 0.442 | air | asphere |
| 10 | 2.392 | 0.45 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.914 | 0.4 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.31504 | -2.184E-02 | 4.162E-02 | -1.2173E-01 | 1.2637E-01 | -5.4821E-02 | 0 | 0 |
| 3 | -90 | -2.555E-02 | 1.4387E-01 | -3.9128E-01 | 4.4331E-01 | -1.8355E-01 | 0 | 0 |
| 4 | -90 | -6.5043E-02 | 2.192E-01 | -4.5499E-01 | 4.973E-01 | -1.9159E-01 | 0 | 0 |
| 5 | -23.442 | 1.1877E-01 | -5.6213E-02 | 1.973E-03 | 6.0775E-02 | -1.3858E-02 | 0 | 0 |
| 6 | 25.892 | -9.6721E-02 | -2.5499E-01 | 7.8349E-01 | -1.205E+00 | 9.3455E-01 | -2.9675E-01 | 2.1621E-02 |
| 7 | 89.907 | -1.2255E-01 | -1.459E-01 | 1.8144E-01 | 1.2357E-01 | -4.4768E-01 | 3.6866E-01 | -9.576E-02 |
| 8 | 0.70929 | 1.6038E-01 | -2.5373E-01 | 2.0345E-01 | -1.3552E-01 | 4.3918E-02 | -5.0155E-03 | 0 |
| 9 | 65.412 | 1.2485E-01 | 1.5214E-02 | -1.1281E-01 | 5.8076E-02 | -1.167E-02 | 8.4596E-04 | 0 |
| 10 | -90 | -4.4319E-01 | 3.311E-01 | -1.3212E-01 | 3.3089E-02 | -5.1641E-03 | 4.5828E-04 | -1.7642E-05 |
| 11 | -9.7455 | -1.6104E-01 | 6.9374E-02 | -1.6428E-02 | 1.5595E-03 | -2.2552E-05 | 5.7368E-06 | -1.0894E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16 | mm | 0.128 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.6 | mm | 0.0528 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.04 | mm | 0.0243 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
