# Miniature camera lens, 6 elements, 3.47 mm, f/2

- lens: US9170400B2/embodiment-1
- source: US9170400B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.47 mm at f/2, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.055 | 0.436 | 1.535 / 56.3 | element 1, asphere |
| 2 | 5.815 | 0.064 | air | asphere |
| 3 | infinity | 0.397 | air | stop |
| 4 | 3.238 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.977 | 0.198 | air | asphere |
| 6 | 2.659 | 0.475 | 1.53 / 55.8 | element 3, asphere |
| 7 | 4.901 | 0.256 | air | asphere |
| 8 | -3.584 | 0.475 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.521 | 0.035 | air | asphere |
| 10 | -3.811 | 0.664 | 1.53 / 55.8 | element 5, asphere |
| 11 | -0.715 | 0.085 | air | asphere |
| 12 | 7.371 | 0.274 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.578 | 0.8 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.0194 | -3.7725E-02 | -3.2839E-03 | -3.7996E-02 | -3.4633E-03 | 2.4365E-02 | -2.904E-02 |
| 2 | -1 | -3.135E-02 | -3.0835E-02 | 3.3825E-02 | -4.2154E-02 | -3.2997E-02 | 3.4261E-02 |
| 4 | -18.101 | -1.2624E-01 | -1.1921E-02 | -4.2324E-02 | 3.514E-02 | -4.3704E-02 | 2.4948E-02 |
| 5 | -9.6709 | -5.3398E-02 | -2.1497E-02 | 5.5818E-03 | -1.3634E-02 | 1.0261E-02 | -1.2555E-03 |
| 6 | -13.79 | 9.2669E-03 | -7.0849E-03 | 1.2561E-02 | -1.3439E-02 | 3.1719E-03 | -1.6891E-04 |
| 7 | -20 | -1.9461E-02 | -1.6379E-02 | 8.3751E-03 | -3.5147E-03 | -3.1053E-04 | 0 |
| 8 | 4.2021 | 2.2335E-02 | 7.5734E-03 | -1.6317E-02 | 1.5897E-02 | -4.2519E-03 | 3.3195E-04 |
| 9 | -1.9404 | 1.4684E-02 | 3.2847E-03 | -2.8133E-04 | 2.0961E-04 | 3.8732E-04 | 0 |
| 10 | -0.2498 | 9.646E-03 | 3.1046E-03 | -2.1596E-03 | -1.271E-03 | -4.8945E-04 | 3.3994E-05 |
| 11 | -5.667 | -7.4826E-02 | 3.2747E-02 | -9.8268E-03 | 3.8125E-03 | -4.6438E-04 | -9.8855E-05 |
| 12 | -1 | -8.9919E-02 | 7.9325E-03 | 4.7429E-03 | -8.4528E-04 | -9.9916E-05 | 2.03E-05 |
| 13 | -4.826 | -5.3155E-02 | 1.2765E-02 | -2.1281E-03 | 1.6626E-04 | -6.4657E-06 | 2.3319E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.72 | mm | 0.0458 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.45 | mm | 0.0676 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.22 | mm | 0.0818 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.19 | mm | 0.00952 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
