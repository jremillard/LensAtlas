# Wide-angle lens, 4 elements, 1.9 mm, f/2.4

- lens: US8432622B2/embodiment-6
- source: US8432622B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 2.4
- half_field_deg: 48.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.9 mm at f/2.4, with a half field of
48.4 degrees.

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
- Half field: 48.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.507 | 1.576 | 1.569 / 56.1 | element 1, asphere |
| 2 | 3.4113 | 1.251 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -100 | 1.543 | 1.535 / 56.3 | element 2, asphere |
| 5 | -0.73855 | 0.167 | air | asphere |
| 6 | -6.018 | 0.5 | 1.614 / 25.6 | element 3, asphere |
| 7 | 1.01152 | 0.212 | air | asphere |
| 8 | 3.5594 | 1.564 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.7629 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.705 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 3.5304E-02 | -5.049E-03 | 4.97684E-04 | -2.16129E-05 | 3.22288E-07 |
| 2 | -2.70689 | 4.51212E-02 | 2.26284E-01 | -3.02986E-01 | 1.88768E-01 | -4.07429E-02 |
| 4 | -16.8162 | -1.07372E-01 | 6.47664E-02 | -3.77138E-01 | 4.37744E-01 | 0 |
| 5 | -2.82234 | -1.64736E-01 | 5.40315E-02 | -4.38622E-02 | 1.00789E-02 | 0 |
| 6 | 16.2671 | -6.26836E-02 | 1.56306E-02 | 2.88303E-03 | 2.7428E-04 | 6.66526E-04 |
| 7 | -6.71404 | -2.81189E-02 | 9.48768E-03 | -2.45078E-03 | -2.5292E-04 | 5.01832E-05 |
| 8 | -12.1394 | 3.85886E-02 | -1.15614E-02 | 3.25562E-04 | 8.33952E-04 | -1.72403E-04 |
| 9 | -0.534052 | 2.99113E-02 | -5.42306E-04 | 2.66125E-03 | -2.99724E-04 | -3.87898E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
