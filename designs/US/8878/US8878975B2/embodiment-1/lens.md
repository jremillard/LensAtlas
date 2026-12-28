# Miniature camera lens, 4 elements, 3.52 mm, f/2.55

- lens: US8878975B2/embodiment-1
- source: US8878975B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.55
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.52 mm at f/2.55, with a half field
of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.29295 | 0.557 | 1.544 / 55.9 | element 1, asphere |
| 2 | -13.9598 | -0.006 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | -4.5587 | 0.262 | 1.65 / 21.4 | element 2, asphere |
| 5 | 14.8206 | 0.464 | air | asphere |
| 6 | -2.38817 | 1.051 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.08741 | 0.454 | air | asphere |
| 8 | -3.6997 | 0.33 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.62244 | 0.5 | air | asphere |
| 10 | infinity | 0.11 | 1.517 / 64.2 |  |
| 11 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.62331 | 9.30866E-03 | -6.2981E-02 | 4.82118E-02 | -2.85265E-01 | 0 | 0 | 0 |
| 2 | 1 | -5.81695E-02 | -2.50483E-02 | -2.17803E-01 | 1.51411E-01 | 0 | 0 | 0 |
| 4 | -43.3362 | 1.82683E-01 | -1.09737E-02 | 1.58387E-02 | 4.09189E-02 | 5.4654E-02 | 0 | 0 |
| 5 | 50 | 3.4293E-01 | -5.67721E-02 | 2.25913E-01 | 0 | 0 | 0 | 0 |
| 6 | 2.81613 | -1.85021E-02 | -1.00809E-02 | -5.60803E-02 | -2.52106E-01 | 4.31401E-01 | -5.29574E-02 | -3.44417E-01 |
| 7 | -4.06748 | -1.48166E-01 | 1.0901E-01 | -4.08772E-02 | -1.28233E-02 | 1.02305E-02 | 2.08439E-03 | -1.89201E-03 |
| 8 | 1.04647 | -7.22113E-02 | 3.04849E-02 | -1.8333E-03 | -5.23816E-04 | -1.20641E-04 | 4.45191E-05 | -1.52191E-06 |
| 9 | -10.8003 | -7.37793E-02 | 2.9347E-02 | -8.53251E-03 | 1.31579E-03 | -2.91718E-05 | -1.88008E-05 | 1.70109E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
