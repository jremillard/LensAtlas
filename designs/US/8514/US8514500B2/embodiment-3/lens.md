# Miniature camera lens, 5 elements, 4.24 mm, f/2.65

- lens: US8514500B2/embodiment-3
- source: US8514500B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.65
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.24 mm at f/2.65, with a half field of
33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.148 | air | stop |
| 2 | 1.51382 | 0.614 | 1.535 / 56.3 | element 1, asphere |
| 3 | -16.5859 | 0.05 | air | asphere |
| 4 | 10.183 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.67497 | 0.83 | air | asphere |
| 6 | -0.69064 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | -0.97277 | 0.05 | air | asphere |
| 8 | 1.34753 | 0.686 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.58746 | 0.25 | air | asphere |
| 10 | 25.8204 | 0.737 | 1.535 / 56.3 | element 5, asphere |
| 11 | -16.3399 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.473 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.15862 | 9.86562E-03 | -1.94911E-02 | -5.22519E-02 | -1.17855E-01 | 1.61659E-01 | -1.4792E-01 | -4.70789E-02 |
| 3 | 2.88672 | -1.23067E-01 | -4.19284E-02 | -2.19186E-02 | -3.07602E-02 | 8.40776E-03 | 6.45731E-02 | -7.40079E-02 |
| 4 | 2.95785 | 2.95612E-03 | 1.26343E-02 | -1.26335E-02 | -7.0517E-02 | 2.85176E-01 | -1.16422E-01 | -2.18195E-02 |
| 5 | -0.844812 | 1.31051E-01 | 1.54739E-02 | 9.02303E-02 | -1.1569E-01 | -1.72842E-02 | 2.74901E-01 | -9.75137E-02 |
| 6 | -4.54291 | -4.38869E-01 | 3.27439E-01 | 8.54154E-02 | -8.43531E-02 | -3.83334E-01 | 6.97881E-01 | -4.22205E-01 |
| 7 | -1.2887 | -5.62199E-02 | -3.73914E-03 | 7.74361E-02 | 6.25459E-02 | -3.92733E-02 | -4.2671E-02 | 2.06193E-02 |
| 8 | -16.3212 | -1.32922E-01 | 4.64039E-02 | -1.16172E-02 | -1.50765E-03 | -4.32811E-04 | 4.90455E-04 | 0 |
| 9 | -7.01849 | -7.61412E-02 | 2.16208E-02 | -6.42259E-03 | 7.5896E-04 | -2.88259E-06 | 0 | 0 |
| 10 | -1 | -1.75998E-02 | 3.22757E-03 | 3.05365E-04 | -3.73619E-05 | -1.15524E-05 | 0 | 0 |
| 11 | -1 | -2.98901E-02 | 4.91235E-03 | 2.86462E-04 | -4.06641E-05 | -9.17646E-06 | -6.24804E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.72 | mm | 0.0458 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.16 | mm | 0.0653 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.83 | mm | 0.151 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
