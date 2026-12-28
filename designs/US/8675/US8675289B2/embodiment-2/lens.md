# Miniature camera lens, 5 elements, 2.93 mm, f/2.35

- lens: US8675289B2/embodiment-2
- source: US8675289B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.35
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.93 mm at f/2.35, with a
half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.119 | air | stop |
| 2 | 1.45411 | 0.416 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.9042 | 0.166 | air | asphere |
| 4 | -68.9655 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.14146 | 0.106 | air | asphere |
| 6 | 9.2444 | 0.475 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.35702 | 0.343 | air | asphere |
| 8 | -0.63001 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.69947 | 0.173 | air | asphere |
| 10 | 2.15512 | 0.58 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.92794 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.119189 | 2.838E-03 | 5.88342E-02 | -2.70836E-01 | 6.94897E-01 | -1.68947E+00 | 8.21146E-02 | 0 |
| 3 | -1 | -1.3663E-01 | -4.28918E-02 | -1.20364E-01 | -7.60301E-01 | -1.06898E+00 | -1.29541E-01 | 0 |
| 4 | -1 | -5.71493E-01 | 6.66416E-01 | -1.63486E+00 | 5.35974E-01 | -1.21658E+00 | 7.48578E-02 | 0 |
| 5 | -26.2139 | -2.44833E-01 | 3.84414E-01 | -5.83511E-01 | 3.01572E-03 | -5.19946E-04 | 5.49395E-02 | 0 |
| 6 | 3 | -2.3653E-01 | 8.1581E-02 | 6.25944E-01 | -4.22372E-01 | -1.68576E+00 | 2.97235E+00 | -1.60448E+00 |
| 7 | 0.939146 | 1.70485E-02 | -3.59319E-02 | 1.11889E-01 | 6.88362E-01 | -4.63342E-01 | 7.36339E-02 | 0 |
| 8 | -2.19612 | 8.75181E-02 | -7.21832E-01 | 1.45522E+00 | -1.1634E+00 | 8.50274E-02 | 4.3141E-01 | -3.23651E-01 |
| 9 | -0.75558 | 4.89289E-01 | -3.66471E-01 | 1.23096E-01 | 2.23102E-01 | -1.08355E-01 | -1.46008E-01 | 1.09012E-01 |
| 10 | -30 | -2.47389E-01 | 6.51623E-02 | -4.38007E-02 | 1.20796E-02 | 2.56258E-03 | -1.23052E-03 | 8.02072E-04 |
| 11 | -6.82458 | -1.20002E-01 | 5.0155E-02 | -2.24373E-02 | 5.66814E-03 | -8.55173E-04 | 7.07758E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.72 | mm | 0.222 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
