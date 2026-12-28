# Miniature camera lens, 4 elements, 2.12 mm, f/2.08

- lens: US8508863B2/embodiment-2
- source: US8508863B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.08
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.12 mm at f/2.08, with a half field of 37.5
degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.157 | air | stop |
| 2 | 2.27287 | 0.622 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.6729 | 0.245 | air | asphere |
| 4 | -2.32781 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 10.9736 | 0.135 | air | asphere |
| 6 | -3.6344 | 0.733 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.77203 | 0.05 | air | asphere |
| 8 | 0.8427 | 0.346 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.51921 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.516 / 64.1 |  |
| 11 | infinity | 0.355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.31573E-02 | -1.80275E-01 | 5.24707E-01 | -1.31565E+00 | 0 | 0 | 0 |
| 3 | -1.40191 | -2.31773E-01 | -2.27075E-01 | 5.67745E-01 | -8.71918E-01 | 0 | 0 | 0 |
| 4 | 0.409866 | -7.0778E-01 | 3.80154E-01 | 1.39501E-01 | -2.54884E-01 | -4.38517E-02 | 0 | 0 |
| 5 | -54.7171 | -3.64348E-01 | 3.75345E-01 | -2.23041E-01 | -9.93561E-02 | 6.94818E-02 | 0 | 0 |
| 6 | -9.10089 | 4.36703E-01 | -1.97281E+00 | 5.87896E+00 | -1.17273E+01 | 1.39761E+01 | -9.15102E+00 | 2.49313E+00 |
| 7 | -2.94255 | -2.09739E-01 | 5.07209E-02 | 9.50242E-02 | -9.04933E-02 | -1.2549E-02 | 2.61584E-02 | 0 |
| 8 | -2.6368 | -2.30049E-01 | 8.36046E-02 | -6.13183E-03 | -1.16057E-02 | -1.71201E-02 | 2.38498E-02 | -7.51253E-03 |
| 9 | -2.66598 | -1.7788E-01 | 7.59091E-02 | 7.3198E-03 | -5.47812E-02 | 4.25888E-02 | -1.40302E-02 | 1.69933E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
