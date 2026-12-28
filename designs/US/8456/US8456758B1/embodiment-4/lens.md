# Miniature camera lens, 5 elements, 3.89 mm, f/2.46

- lens: US8456758B1/embodiment-4
- source: US8456758B1
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.46
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.89 mm at f/2.46, with a half field
of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.46155 | 0.541 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.608 | 0.079 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 8.9056 | 0.314 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.79889 | 0.195 | air | asphere |
| 6 | 4.7135 | 0.492 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.6632 | 0.624 | air | asphere |
| 8 | -1.10483 | 0.36 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.3475 | 0.123 | air | asphere |
| 10 | 2.08008 | 0.7 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.27111 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.214944 | -1.41695E-02 | 5.94592E-02 | -2.06559E-01 | 2.65459E-01 | -1.73009E-01 | -3.62292E-03 | 0 |
| 2 | 14.3813 | -1.97189E-01 | 9.98624E-02 | -9.66015E-02 | -1.1292E-01 | -3.51899E-02 | 6.93643E-03 | 0 |
| 4 | -84.4882 | -2.37809E-01 | 4.75319E-01 | -3.85618E-01 | 5.91359E-02 | 1.70813E-02 | -7.61153E-03 | 0 |
| 5 | -12.0099 | -1.24569E-01 | 4.07448E-01 | -1.8382E-01 | 1.41802E-02 | 1.5453E-02 | -4.03665E-02 | 0 |
| 6 | -20.3037 | -1.31422E-01 | 7.81618E-03 | 1.55346E-01 | 1.91765E-02 | -2.79591E-01 | 3.41477E-01 | -1.62513E-01 |
| 7 | -17.8786 | -9.34072E-02 | -8.80933E-02 | 1.39578E-01 | -1.20164E-02 | -2.13617E-02 | -2.56032E-03 | 0 |
| 8 | -3.46677 | 4.72951E-02 | -4.34127E-01 | 4.51366E-01 | -1.47457E-01 | 1.4769E-02 | -1.38318E-02 | -2.96287E-03 |
| 9 | -0.352703 | 1.27249E-01 | -1.38734E-01 | 3.73655E-02 | 5.56825E-02 | -9.97086E-03 | -2.06141E-02 | 6.87663E-03 |
| 10 | -15.6169 | -1.66653E-01 | 5.05339E-02 | -1.18038E-02 | 1.93497E-03 | 5.48904E-04 | -1.83349E-04 | 8.45456E-06 |
| 11 | -6.29881 | -7.49457E-02 | 2.75418E-02 | -8.23131E-03 | 1.57091E-03 | -1.73186E-04 | 9.19346E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.15 | mm | 0.0332 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.8 | mm | 0.182 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.64 | mm | 0.0691 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
