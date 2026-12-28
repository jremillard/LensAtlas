# Miniature camera lens, 5 elements, 9.06 mm, f/2.77

- lens: US10379322B2/embodiment-8
- source: US10379322B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.06
- f_number: 2.77
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.06 mm at f/2.77, with a half field of 16.4 degrees.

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
- Half field: 16.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.489 | air | stop |
| 2 | 2.759 | 0.8 | 1.545 / 56 | element 1, asphere |
| 3 | 16.977 | 0.283 | air | asphere |
| 4 | -7.357 | 0.297 | 1.614 / 26 | element 2, asphere |
| 5 | 2.897 | 0.282 | air | asphere |
| 6 | infinity | 0.132 | air |  |
| 7 | 3.127 | 0.726 | 1.639 / 23.5 | element 3, asphere |
| 8 | -7.997 | 0.04 | air | asphere |
| 9 | 34.124 | 0.649 | 1.544 / 56 | element 4, asphere |
| 10 | -2.742 | 0.04 | air | asphere |
| 11 | -153.846 | 0.518 | 1.584 / 28.2 | element 5, asphere |
| 12 | 1.73 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.2 | air |  |
| 15 | infinity | 5 | 1.517 / 64.2 |  |
| 16 | infinity | 1.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30107 | 2.6963E-03 | 2.8908E-03 | -3.1588E-03 | 1.2513E-03 | -2.8332E-04 | 0 | 0 |
| 3 | 49.105 | 6.8466E-03 | -1.2867E-03 | 1.6059E-03 | -1.6728E-03 | 2.3817E-04 | 0 | 0 |
| 4 | -98.738 | -1.1635E-01 | 1.4017E-01 | -8.1544E-02 | 2.6777E-02 | -4.7155E-03 | 3.4408E-04 | 0 |
| 5 | -10.433 | -1.229E-01 | 1.305E-01 | -5.3881E-02 | 5.9499E-03 | 3.1071E-03 | -1.0642E-03 | 8.3281E-05 |
| 7 | -4.1798 | -4.9279E-02 | -1.8425E-03 | 2.471E-02 | -1.5822E-02 | 4.2806E-03 | -5.4174E-04 | 2.3783E-05 |
| 8 | -98.46 | 3.5837E-02 | -1.1995E-01 | 1.2526E-01 | -6.8626E-02 | 2.0543E-02 | -3.2975E-03 | 2.3136E-04 |
| 9 | -90.208 | 7.4994E-02 | -1.484E-01 | 1.409E-01 | -6.7682E-02 | 1.7171E-02 | -2.308E-03 | 1.3562E-04 |
| 10 | -26.294 | 1.0424E-02 | -7.5498E-02 | 1.0404E-01 | -6.2587E-02 | 1.9785E-02 | -3.4864E-03 | 2.7602E-04 |
| 11 | 90 | 4.9873E-02 | -1.7315E-01 | 2.2362E-01 | -1.5612E-01 | 5.9353E-02 | -1.1604E-02 | 8.9863E-04 |
| 12 | -9.6394 | 8.9901E-02 | -1.4447E-01 | 1.5129E-01 | -1.0393E-01 | 4.2802E-02 | -9.4088E-03 | 8.386E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.06 | mm | 0.0362 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.93 | mm | 0.0474 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.35 | mm | 0.0268 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.92 | mm | 0.0234 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
