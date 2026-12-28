# Wide-angle lens, 5 elements, 3.072 mm, f/2

- lens: US9874722B2/embodiment-5
- source: US9874722B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.072
- f_number: 2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.072 mm at f/2,
with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17441 | air | stop |
| 2 | 1.877 | 0.291633 | 1.583 / 30.2 | element 1, asphere |
| 3 | 4.06658 | 0.316187 | air | asphere |
| 4 | -10.1091 | 0.409057 | 1.565 / 58 | element 2, asphere |
| 5 | -12.4837 | 0.051233 | air | asphere |
| 6 | 5.92541 | 0.576756 | 1.65 / 21.4 | element 3, asphere |
| 7 | 32.70513 | 0.182028 | air | asphere |
| 8 | -2.6559 | 1.436919 | 1.565 / 58 | element 4, asphere |
| 9 | -0.88685 | 0.05 | air | asphere |
| 10 | 5.3738 | 0.719329 | 1.634 / 23.8 | element 5, asphere |
| 11 | 0.94863 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.362488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.898419 | 7.57889E-02 | 2.00574E-02 | -5.35177E-02 | 1.12972E-01 | -1.0736E-01 | 2.2206E-02 |
| 3 | 2.201514 | 1.96262E-02 | -5.1128E-02 | 1.22456E-01 | -1.77441E-01 | 6.61941E-02 | -1.12144E-02 |
| 4 | 47.365798 | -2.77771E-02 | -3.83429E-02 | 6.9824E-03 | -1.07919E-02 | -9.59444E-02 | 2.19634E-02 |
| 5 | 49.999846 | -3.17649E-01 | 1.12207E-01 | 1.11784E-02 | -1.043E-01 | 1.29766E-02 | -1.95273E-02 |
| 6 | -50 | -3.05247E-01 | 1.29093E-02 | 7.52215E-02 | -4.1052E-01 | 4.97363E-01 | -3.04967E-01 |
| 7 | 48.577511 | -3.1156E-02 | -4.89053E-02 | 3.06016E-02 | -1.08111E-02 | 4.23316E-04 | 7.68035E-04 |
| 8 | -4.171536 | -1.71318E-02 | 2.16362E-02 | -1.23317E-02 | 4.09103E-03 | 8.35031E-04 | -3.9241E-04 |
| 9 | -2.809738 | -5.28008E-02 | -2.52606E-02 | 2.08644E-02 | -6.71711E-03 | 9.11449E-04 | 3.81218E-05 |
| 10 | -50 | -1.77724E-02 | -2.3654E-02 | -7.86477E-03 | 1.16802E-02 | -3.81466E-03 | 3.89495E-04 |
| 11 | -5.295357 | -1.06711E-02 | -1.22919E-02 | 5.10738E-03 | -9.07942E-04 | 7.46277E-05 | -2.32533E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07211 | mm | 0.0123 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.66505 | mm | 0.0453 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.9473 | mm | 0.0876 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.81565 | mm | 0.0145 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.9254 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 11.0394): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value (~0.8% off).
