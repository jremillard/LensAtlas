# Miniature camera lens, 5 elements, 3.9 mm, f/2.85

- lens: US8284291B2/embodiment-4
- source: US8284291B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.85
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.9 mm at f/2.85, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.42677 | 0.512 | 1.544 / 55.9 | element 1, asphere |
| 3 | -69.75549 | 0.08 | air | asphere |
| 4 | -52.41625 | 0.29 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.02472 | 0.445 | air | asphere |
| 6 | -3.89004 | 0.303 | 1.634 / 23.8 | element 3, asphere |
| 7 | -8.87532 | 0.214 | air | asphere |
| 8 | -3.53317 | 0.85 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.87684 | 0.349 | air | asphere |
| 10 | -2.37655 | 0.409 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.76269 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.03406 | 2.52719E-01 | -2.95462E-01 | 3.63663E-01 | -4.12187E-01 | 1.88902E-02 | -1.58579E-02 |
| 3 | -1 | -5.41881E-02 | -1.20016E-02 | -2.02046E-01 | 1.70261E-01 | -3.24745E-01 | 1.07361E-01 |
| 4 | -1 | 2.06788E-02 | 2.1107E-02 | 1.94998E-01 | -9.40797E-01 | 1.42254E+00 | -7.1628E-01 |
| 5 | 2.64437 | 5.7913E-02 | 8.38295E-02 | 5.73653E-02 | -2.19256E-01 | 4.47389E-01 | -1.67673E-01 |
| 6 | -31.6098 | -2.80465E-01 | -1.79698E-01 | 4.14579E-01 | -4.33381E-01 | 2.87655E-01 | 0 |
| 7 | 20.7188 | -1.21604E-01 | -1.248E-01 | 1.82554E-01 | -4.58307E-02 | 9.67362E-03 | 0 |
| 8 | 5.05796 | -2.20965E-02 | 8.13053E-02 | -2.2295E-01 | 2.95345E-01 | -1.70631E-01 | 3.68023E-02 |
| 9 | -3.00763 | -1.48137E-01 | 1.55132E-01 | -1.27533E-01 | 6.6354E-02 | -1.65314E-02 | 1.27449E-03 |
| 10 | -8.13548 | -5.53829E-03 | -2.89847E-02 | 1.18443E-02 | -8.06426E-04 | -1.85387E-04 | 2.24795E-05 |
| 11 | -14.8294 | -5.87746E-02 | 1.66696E-02 | -6.50097E-03 | 1.65245E-03 | -2.31931E-04 | 1.42507E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.19 | mm | 0.0895 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
