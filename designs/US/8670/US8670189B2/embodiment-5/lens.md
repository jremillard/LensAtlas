# Miniature camera lens, 4 elements, 2.76 mm, f/2.38

- lens: US8670189B2/embodiment-5
- source: US8670189B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.38
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.76 mm at f/2.38, with a
half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.058 | air | stop |
| 2 | 1.47971 | 0.478 | 1.544 / 55.9 | element 1, asphere |
| 3 | -23.066 | 0.432 | air | asphere |
| 4 | -1.08158 | 0.256 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.59559 | 0.22 | air | asphere |
| 6 | 2.77778 | 0.598 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.14853 | 0.07 | air | asphere |
| 8 | 1.8735 | 0.27 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.7069 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.58176 | -3.31918E-02 | 1.88849E-01 | -2.46261E+00 | 6.79053E+00 | -8.54046E+00 | 0 | 0 |
| 3 | -1 | -2.55584E-01 | -4.82076E-02 | -1.47016E+00 | 4.0283E+00 | -4.20033E+00 | 0 | 0 |
| 4 | 0.404558 | -5.20958E-01 | 7.22308E-01 | 2.20292E+00 | 6.98326E-01 | -6.22777E+00 | -7.79857E-01 | 6.03233E+00 |
| 5 | 4.6497 | -6.77623E-01 | 1.09765E+00 | 1.26331E-01 | 4.83474E-01 | -1.79109E-01 | -1.18633E+00 | 4.65992E-01 |
| 6 | -2.91192 | -1.32076E-01 | 6.28249E-02 | -1.28954E-02 | -1.439E-02 | 2.96171E-03 | 7.17416E-03 | -2.52067E-03 |
| 7 | -15.7224 | 4.17956E-01 | -4.58137E-01 | 1.62644E-01 | 3.85953E-03 | -1.35248E-02 | -3.76984E-03 | 2.46792E-03 |
| 8 | -1.79598 | -1.7617E-01 | 9.22004E-02 | -4.59993E-02 | -1.16433E-02 | 2.25143E-03 | 1.70269E-03 | 1.10643E-04 |
| 9 | -6.32205 | -1.13682E-01 | 6.60126E-02 | -4.43086E-02 | 7.17193E-03 | 2.07002E-03 | -8.68317E-04 | 9.84146E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.13 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
