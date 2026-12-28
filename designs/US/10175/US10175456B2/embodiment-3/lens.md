# Miniature camera lens, 6 elements, 5.05 mm, f/2.48

- lens: US10175456B2/embodiment-3
- source: US10175456B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.05
- f_number: 2.48
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.05 mm at f/2.48, with a half field of 27 degrees.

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
- Half field: 27.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.54 | air | stop |
| 2 | 1.238 | 0.744 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.996 | 0.195 | air | asphere |
| 4 | -3.846 | 0.21 | 1.66 / 20.4 | element 2, asphere |
| 5 | 8.836 | 0.113 | air | asphere |
| 6 | 2.965 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.406 | 0.94 | air | asphere |
| 8 | -17.762 | 0.25 | 1.66 / 20.4 | element 4, asphere |
| 9 | 21.874 | 0.16 | air | asphere |
| 10 | -2.019 | 0.277 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.576 | 0.073 | air | asphere |
| 12 | -18.26 | 0.7 | 1.66 / 20.4 | element 6, asphere |
| 13 | -13.778 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29491 | 1.9821E-02 | 2.038E-03 | 3.7921E-02 | -4.0955E-02 | 3.2568E-02 | 0 | 0 |
| 3 | 90 | 7.1345E-02 | 6.1649E-02 | -2.4561E-01 | 4.0071E-01 | -2.4713E-01 | 0 | 0 |
| 4 | -39.686 | 3.3661E-01 | -4.1403E-01 | 5.5608E-01 | -3.3912E-01 | -9.9135E-02 | 0 | 0 |
| 5 | 34.928 | 2.6993E-01 | 6.8333E-03 | -2.7816E-01 | 2.0086E+00 | -1.8982E+00 | 0 | 0 |
| 6 | -85.381 | 3.4788E-02 | -3.7715E-01 | 1.3738E+00 | -5.36E-01 | -4.8671E-01 | 0 | 0 |
| 7 | 1.0341 | -1.7544E-01 | 5.1046E-01 | -8.0723E-01 | 1.5093E+00 | -1.0378E+00 | 0 | 0 |
| 8 | 20.024 | -3.8486E-01 | 3.6045E-01 | -6.8416E-01 | 6.8026E-01 | -3.4679E-01 | 8.2347E-02 | 0 |
| 9 | -20.642 | -5.3968E-01 | 6.4155E-01 | -5.8771E-01 | 3.4634E-01 | -1.0798E-01 | 1.3404E-02 | 0 |
| 10 | -11.16 | -4.0499E-01 | 6.0911E-01 | -4.2311E-01 | 1.4101E-01 | -1.9129E-02 | 4.4604E-04 | 0 |
| 11 | -39.027 | 4.5015E-02 | -2.6138E-01 | 3.0086E-01 | -1.5496E-01 | 3.6473E-02 | -3.1809E-03 | 0 |
| 12 | 75.376 | 1.3953E-03 | -2.2789E-01 | 2.9621E-01 | -1.6612E-01 | 4.8E-02 | -7.0116E-03 | 4.1144E-04 |
| 13 | -89.463 | -1.3305E-01 | 9.1354E-02 | -5.1151E-02 | 2.0536E-02 | -5.1334E-03 | 6.8421E-04 | -3.6282E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.03 | mm | 0.0322 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.35 | mm | 0.283 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.82 | mm | 0.119 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 80.07 | mm | 0.641 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
