# Miniature camera lens, 5 elements, 2.01 mm, f/2.1

- lens: US8780460B2/embodiment-2
- source: US8780460B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.01
- f_number: 2.1
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 2.01 mm at f/2.1, with a half field of 37.8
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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 1.097 | 0.336 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.853 | 0.097 | air | asphere |
| 4 | 1.247 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.198 | 0.181 | air | asphere |
| 6 | -5.922 | 0.505 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.47 | 0.05 | air | asphere |
| 8 | -0.397 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.56 | 0.035 | air | asphere |
| 10 | 1.39 | 0.3 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.539 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.066312 | -4.0346E-02 | 4.3541E-01 | -2.817E+00 | 1.0046E+01 | -2.057E+01 | -1.4193E+00 | 0 |
| 3 | -12.501 | -6.3188E-01 | 5.3753E-01 | -3.676E+00 | 2.2726E+00 | -6.9744E+00 | -1.0239E+01 | 0 |
| 4 | -0.17941 | -1.2762E+00 | -1.1292E+00 | -1.9135E+00 | 6.0791E-01 | -4.8083E-01 | -1.7379E+01 | 0 |
| 5 | -1.5925 | -3.8821E-01 | -1.6169E+00 | 1.8022E+00 | 1.2536E+01 | -4.4644E+01 | 3.137E+01 | 0 |
| 6 | -30 | -1.0237E-02 | -1.2814E+00 | 5.3858E+00 | -5.3728E+00 | -1.0121E+01 | 3.826E+01 | -5.5416E+01 |
| 7 | -2.0775 | 1.8753E-01 | -9.0888E-01 | 2.5281E+00 | -5.6207E+00 | 6.2164E+00 | 3.6163E+00 | 0 |
| 8 | -2.2847 | 7.2886E-01 | -8.3712E-01 | 4.2414E+00 | -1.8083E+01 | 3.6895E+01 | -4.0157E+01 | 1.9217E+01 |
| 9 | -3.717 | -1.8633E-01 | 2.0475E+00 | -5.1993E+00 | 8.773E+00 | -8.4976E+00 | 3.6688E+00 | -4.1344E-01 |
| 10 | -1.0892 | -1.5726E+00 | 3.8721E+00 | -7.8969E+00 | 1.0992E+01 | -8.9456E+00 | 3.8481E+00 | -6.8109E-01 |
| 11 | -4.8361 | -6.3402E-01 | 1.2213E+00 | -1.958E+00 | 2.0431E+00 | -1.3226E+00 | 4.827E-01 | -7.4915E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.01 | mm | 0.00804 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 57 | mm | 0.456 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.91 | mm | 0.00728 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
