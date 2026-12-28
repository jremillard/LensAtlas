# Miniature camera lens, 5 elements, 5.67 mm, f/2.75

- lens: US9864165B2/embodiment-4
- source: US9864165B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.67
- f_number: 2.75
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.67 mm at f/2.75, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.454 | air | stop |
| 2 | 1.346 | 0.723 | 1.535 / 55.7 | element 1, asphere |
| 3 | 12.631 | 0.2 | air | asphere |
| 4 | -56.028 | 0.3 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.601 | 0.467 | air | asphere |
| 6 | 6.2 | 0.352 | 1.65 / 21.4 | element 3, asphere |
| 7 | -54.235 | 0.409 | air | asphere |
| 8 | -4.023 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | -12.539 | 0.819 | air | asphere |
| 10 | -2.529 | 0.43 | 1.65 / 21.4 | element 5, asphere |
| 11 | -6.001 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.592 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.2716 | 1.5281E-01 | -5.4494E-02 | 7.5892E-02 | -7.4691E-02 | 4.0083E-02 | -7.4681E-03 |
| 3 | 9.0447 | -1.1364E-01 | 2.6444E-01 | -4.2437E-01 | 4.2551E-01 | -2.2902E-01 | 4.9277E-02 |
| 4 | -90 | -1.6509E-01 | 5.2215E-01 | -8.5278E-01 | 9.4207E-01 | -6.0447E-01 | 1.6157E-01 |
| 5 | 5.7774 | -7.5323E-02 | 3.2358E-01 | -3.0769E-01 | 2.5409E-01 | -1.2377E-01 | 4.9511E-02 |
| 6 | -90 | -2.685E-02 | 1.3283E-02 | 1.6049E-01 | -1.1328E-01 | 2.006E-02 | 0 |
| 7 | -20.005 | -1.0276E-01 | 5.5707E-02 | 8.7292E-02 | 1.6893E-02 | -1.9632E-02 | 0 |
| 8 | -3.7328 | -1.0413E-01 | -1.6627E-01 | 2.7029E-01 | -3.8917E-02 | -6.7163E-02 | 2.4584E-02 |
| 9 | 84.874 | 2.7757E-02 | -1.2399E-01 | 1.9859E-01 | -1.2253E-01 | 3.2266E-02 | -2.9495E-03 |
| 10 | 1.105 | -6.1099E-02 | 3.2981E-02 | -1.3041E-02 | 9.5289E-03 | -3.6212E-03 | 4.4794E-04 |
| 11 | 9.1787 | -1.045E-01 | 3.834E-02 | -1.1911E-02 | 2.938E-03 | -4.9095E-04 | 2.1094E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.67 | mm | 0.0227 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.58 | mm | 0.0686 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.21 | mm | 0.0897 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.07 | mm | 0.0566 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
