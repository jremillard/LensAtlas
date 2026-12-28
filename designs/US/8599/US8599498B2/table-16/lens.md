# Miniature camera lens, 5 elements, 5.46 mm, f/3

- lens: US8599498B2/table-16
- source: US8599498B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 3
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
taking". It has 5 elements and 10 aspheric surfaces. The focal length is 5.46 mm at f/3, with a half
field of 36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1697 | 1.064 | 1.535 / 56.3 | element 1, asphere |
| 2 | 12.304605 | 0.071 | air | asphere |
| 3 | 1.696 | 0.326 | 1.633 / 23.4 | element 2, asphere |
| 4 | 0.963304 | 0.894 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 8.750431 | 0.663 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.244844 | 0.375 | air | asphere |
| 8 | 3.603967 | 0.454 | 1.633 / 23.4 | element 4, asphere |
| 9 | 2.833225 | 0.894 | air | asphere |
| 10 | -2.294771 | 1.09 | 1.535 / 56.3 | element 5, asphere |
| 11 | -8.561664 | 0.25 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.554366 | -4.88427E-03 | -6.90477E-03 | 5.60333E-04 | 8.57935E-05 | 9.77121E-07 | 0 | 0 |
| 2 | -79.7906 | -2.37959E-03 | 8.90932E-03 | -6.76861E-03 | 2.06658E-03 | -2.04404E-04 | 0 | 0 |
| 3 | 0.125679 | -6.35619E-02 | 9.01462E-02 | -4.34394E-02 | 7.24748E-03 | -3.45841E-03 | 0 | 0 |
| 4 | -0.0612449 | -1.08937E-01 | 8.36215E-02 | -6.74902E-04 | -4.33012E-02 | -7.4928E-02 | 0 | 0 |
| 6 | 14.1751 | -7.03632E-03 | -3.32729E-01 | 1.12308E+00 | -2.17988E+00 | 1.45317E+00 | 0 | 0 |
| 7 | -0.00812213 | -1.82584E-01 | -2.3861E-03 | 1.09428E-01 | -1.93381E-01 | 3.63387E-02 | 0 | 0 |
| 8 | -37.6802 | -1.70295E-01 | -8.61622E-02 | 7.35811E-02 | -2.1376E-02 | -1.74569E-02 | 1.06428E-02 | 0 |
| 9 | 0.0131168 | -1.18887E-01 | -3.448E-02 | 6.9415E-02 | -4.40184E-02 | 1.26806E-02 | -1.51171E-03 | 0 |
| 10 | -4.21061 | 6.21409E-02 | -2.20903E-02 | 7.02838E-03 | -1.39556E-03 | 9.12454E-05 | 1.68041E-05 | -3.64435E-06 |
| 11 | 13.4046 | -8.48285E-02 | 1.0431E-02 | -5.58629E-04 | 4.44359E-04 | 4.16587E-06 | -1.15354E-05 | 6.29081E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.75 | mm | 0.038 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.13 | mm | 0.217 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.24 | mm | 0.0499 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
