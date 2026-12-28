# Miniature camera lens, 5 elements, 3.91 mm, f/2.52

- lens: US8339718B1/embodiment-2
- source: US8339718B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.52
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.91 mm at f/2.52, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.15416 | 0.504 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.4403 | -0.008 | air | asphere |
| 3 | infinity | 0.18 | air | stop |
| 4 | -4.6284 | 0.264 | 1.634 / 23.8 | element 2, asphere |
| 5 | -18.7617 | 0.544 | air | asphere |
| 6 | -3.2431 | 0.284 | 1.634 / 23.8 | element 3, asphere |
| 7 | -47.3934 | 0.444 | air | asphere |
| 8 | 4.95 | 1.105 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.15473 | 0.449 | air | asphere |
| 10 | -1.77998 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.1506 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6203 | 7.51491E-04 | 1.16905E-02 | -5.50998E-02 | 2.71766E-02 | -3.36566E-02 | 5.15175E-03 | 0 |
| 2 | -1 | -3.2E-02 | 2.65571E-02 | -7.99375E-02 | -3.75262E-02 | 1.18791E-01 | -5.35846E-02 | 0 |
| 4 | -8.36861 | -2.67673E-02 | 1.33626E-01 | -2.84867E-01 | 2.66123E-01 | -1.07113E-01 | 8.38942E-02 | 0 |
| 5 | -1 | -4.80319E-02 | 7.12903E-02 | -1.37193E-01 | 5.62849E-02 | 3.27215E-02 | 4.06114E-03 | 0 |
| 6 | 1.83412 | -3.09115E-01 | 8.26416E-02 | -1.05323E-01 | 1.19215E-01 | -2.50721E-02 | 5.01605E-04 | 0 |
| 7 | -1 | -2.97455E-01 | 2.11783E-01 | -1.27341E-01 | 6.27075E-02 | -7.4221E-03 | -2.08977E-03 | 0 |
| 8 | -1 | -1.327E-01 | 7.11211E-02 | 8.69048E-03 | -1.92184E-02 | 6.47946E-03 | -7.59677E-04 | 0 |
| 9 | -0.755107 | 9.05106E-02 | -3.29365E-02 | 3.54117E-02 | -1.10288E-02 | 1.20209E-03 | -2.46164E-05 | 0 |
| 10 | -2.80901 | 1.08374E-01 | -4.27944E-02 | 7.56693E-03 | -6.73075E-04 | 5.45251E-05 | -3.93913E-06 | 4.78397E-08 |
| 11 | -9.81397 | -4.99312E-02 | 1.38888E-02 | -5.18502E-03 | 1.25034E-03 | -1.74699E-04 | 1.08934E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.76 | mm | 0.0781 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
