# Miniature camera lens, 4 elements, 4.42 mm, f/2.7

- lens: US9753247B2/embodiment-4
- source: US9753247B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2.7
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.42 mm at f/2.7, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.018 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 2 | 15.556 | -0.028 | air | asphere |
| 3 | infinity | 0.864 | air | stop |
| 4 | -0.744 | 0.35 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.01 | 0.07 | air | asphere |
| 6 | 1.554 | 0.84 | 1.544 / 55.9 | element 3, asphere |
| 7 | 465.116 | 0.091 | air | asphere |
| 8 | -3.359 | 0.826 | 1.64 / 23.3 | element 4, asphere |
| 9 | 88.106 | 1.5 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.968 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.7746 | -5.4743E-02 | -8.654E-02 | 8.2441E-03 | -6.4943E-02 | 0 | 0 |
| 2 | -10 | -1.2101E-01 | -6.991E-02 | -3.2671E-02 | 1.2589E-02 | 0 | 0 |
| 4 | -2.3461 | -1.1896E-01 | -2.7548E-02 | 3.3012E-01 | -1.7093E-01 | 1.2268E-02 | -2.9553E-03 |
| 5 | -2.4089 | -9.5718E-02 | 3.0334E-02 | 1.264E-01 | -5.5507E-02 | 2.0941E-03 | -2.0998E-05 |
| 6 | -6.1682 | 1.0247E-02 | -9.3197E-03 | 3.3709E-03 | -3.1794E-04 | 0 | 0 |
| 7 | -1 | -1.677E-02 | 1.6205E-02 | -5.745E-03 | 9.4727E-04 | 0 | 0 |
| 8 | -9.9064 | 8.7957E-02 | -1.4411E-02 | -7.4225E-04 | 3.8013E-04 | 0 | 0 |
| 9 | -1 | 7.1112E-02 | -8.5486E-03 | -1.4382E-03 | 3.2663E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.82 | mm | 0.0546 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.97 | mm | 0.0718 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.04 | mm | 0.0403 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
