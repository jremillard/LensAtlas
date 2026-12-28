# Miniature camera lens, 5 elements, 2.79 mm, f/2.46

- lens: USRE46747E/embodiment-3
- source: USRE46747E
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.46
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.79 mm at f/2.46, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.175 | air | stop |
| 2 | 0.9659 | 0.372 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.88082 | 0.094 | air | asphere |
| 4 | 5.2971 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.08842 | 0.189 | air | asphere |
| 6 | 5.6346 | 0.288 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.9886 | 0.222 | air | asphere |
| 8 | -1.38308 | 0.246 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.52027 | 0.424 | air | asphere |
| 10 | 0.76689 | 0.306 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.47436 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.516 / 64.1 |  |
| 13 | infinity | 0.203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.152053 | 1.50035E-02 | 3.0748E-02 | -1.47997E-01 | 1.07999E+00 | -2.11199E+00 | 6.571E-01 | 0 |
| 3 | -22.7286 | -3.72892E-01 | 5.50794E-01 | -1.12422E+00 | 4.61048E+00 | -4.21752E-01 | -1.61825E-01 | 0 |
| 4 | -29.5852 | -8.14815E-01 | 1.11088E+00 | 2.23095E+00 | -1.35747E+00 | -4.3011E-01 | 2.7084E-01 | 0 |
| 5 | -26.1302 | -2.44773E-01 | 1.36473E+00 | -1.91585E+00 | 5.41594E+00 | -1.71019E-01 | 1.98721E-01 | 0 |
| 6 | -13.8343 | -1.74641E-01 | -2.75602E-01 | 9.60878E-01 | -1.67591E+00 | -3.03776E+00 | 5.8656E+00 | -3.70216E+00 |
| 7 | -28.6726 | 4.94268E-02 | -4.38237E-01 | 7.7059E-01 | -3.49464E-01 | -2.54616E-01 | 1.61846E-03 | 0 |
| 8 | -9.73941 | 9.6334E-02 | -1.30494E+00 | 2.12276E+00 | -9.31429E-01 | 2.45176E-01 | -1.92494E-01 | -2.26714E-01 |
| 9 | -0.133029 | 2.4038E-01 | -4.26133E-01 | 1.74055E-01 | 4.09076E-01 | -9.4619E-02 | -3.27985E-01 | 1.51163E-01 |
| 10 | -13.2978 | -3.73738E-01 | 1.85615E-01 | -5.3697E-02 | 9.10557E-03 | 4.96456E-03 | -3.14677E-03 | 4.645E-04 |
| 11 | -6.01898 | -1.78979E-01 | 8.53388E-02 | -3.49683E-02 | 9.87231E-03 | -2.30035E-03 | 2.73973E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -79.45 | mm | 0.636 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.66 | mm | 0.0293 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
