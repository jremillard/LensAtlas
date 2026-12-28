# Miniature camera lens, 5 elements, 3.86 mm, f/2.55

- lens: US9091801B2/embodiment-6
- source: US9091801B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.55
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.86 mm at f/2.55, with a half field
of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.714 | 0.539 | 1.544 / 55.9 | element 1, asphere |
| 3 | 47.877 | 0.126 | air | asphere |
| 4 | -2.595 | 0.29 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.18 | 0.1 | air | asphere |
| 6 | -65.36 | 0.266 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.899 | 0.458 | air | asphere |
| 8 | 2.594 | 0.503 | 1.53 / 55.8 | element 4, asphere |
| 9 | 3.001 | 0.587 | air | asphere |
| 10 | 2.081 | 0.7 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.399 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.3668 | 3.7144E-03 | 6.7368E-02 | -4.0678E-01 | 5.959E-01 | -4.3179E-01 | -2.9605E-02 |
| 3 | -1 | -1.9761E-01 | -1.6892E-01 | 8.761E-01 | -1.8511E+00 | 1.4212E+00 | -2.668E-01 |
| 4 | 6.4242 | -7.6204E-02 | 2.7373E-01 | 2.8409E-01 | -1.4226E+00 | 1.1959E+00 | 0 |
| 5 | 0.62034 | 1.6889E-01 | 1.2361E-01 | -5.27E-01 | 2.2688E-01 | 6.1489E-02 | 0 |
| 6 | -15 | 1.0817E-01 | -1.2078E-01 | -2.8019E-01 | 2.7698E-01 | -1.6957E-02 | 0 |
| 7 | -15 | -3.191E-02 | 8.9723E-02 | -1.3128E-01 | -1.5807E-02 | 2.138E-01 | -9.8328E-02 |
| 8 | -1 | -1.1713E-01 | 8.6996E-02 | -7.9216E-02 | 4.1529E-02 | -1.9179E-02 | 4.2072E-03 |
| 9 | 1.4803 | -1.612E-01 | 1.1499E-01 | -5.6002E-02 | 9.957E-03 | 7.8294E-04 | -3.9E-04 |
| 10 | -0.49106 | -2.4438E-01 | 2.8217E-02 | 1.3556E-02 | -3.1072E-03 | -4.0597E-05 | 2.6465E-05 |
| 11 | -0.84133 | -2.1673E-01 | 7.1607E-02 | -1.9895E-02 | 3.503E-03 | -3.5217E-04 | 1.5497E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.25 | mm | 0.026 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.9 | mm | 0.135 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.66 | mm | 0.0453 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.27 | mm | 0.202 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.43 | mm | 0.0994 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
