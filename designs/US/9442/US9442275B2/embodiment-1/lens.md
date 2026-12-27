# Miniature camera lens, 6 elements, 5.29 mm

- lens: US9442275B2/embodiment-1
- source: US9442275B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.29
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.29 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.2552 | 0.6065 | 1.565 / 54.5 | element 1, asphere |
| 2 | 71.1925 | 0.048 | air | asphere |
| 3 | infinity | 0.7787 | air | stop |
| 4 | 6.0791 | 0.4574 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.8666 | 0.5561 | air | asphere |
| 6 | 10.202 | 2.0138 | 1.565 / 58 | element 3, asphere |
| 7 | -2.8694 | 0.494 | air | asphere |
| 8 | -1.0612 | 0.6283 | 1.565 / 54.5 | element 4, asphere |
| 9 | -1.6418 | 0.05 | air | asphere |
| 10 | 2.3012 | 1.0952 | 1.565 / 58 | element 5, asphere |
| 11 | 5.6173 | 0.9863 | air | asphere |
| 12 | -3.1756 | 0.4789 | 1.583 / 30.2 | element 6, asphere |
| 13 | -28.2003 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2563 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.00192977 | 1.05934E-04 | -6.25283E-05 | -1.1621E-06 | 0 | 0 |
| 2 | -0.999323181 | 1.07039E-03 | -2.35638E-04 | 3.5982E-05 | 0 | 0 |
| 4 | -1.0148087 | -2.20151E-03 | 9.9224E-04 | -2.06067E-04 | 0 | 0 |
| 5 | -1.00942908 | 1.28503E-03 | -2.58821E-04 | 4.9918E-06 | 0 | 0 |
| 6 | -1.00291344 | -7.60139E-04 | 1.4048E-04 | -5.5682E-05 | 0 | 0 |
| 7 | -1.0125824 | 2.23748E-03 | 1.22574E-04 | -3.42043E-05 | 0 | 0 |
| 8 | -1.00256929 | 4.97268E-04 | 2.49337E-04 | -3.33577E-05 | 0 | 0 |
| 9 | -1.00696965 | -1.216E-04 | 1.61724E-05 | -3.93832E-06 | -2.21906E-07 | -3.86881E-08 |
| 10 | -1.00641195 | -5.36474E-04 | -4.02556E-05 | 1.54534E-05 | 2.3738E-06 | -1.04159E-07 |
| 11 | -1.0201907 | -4.74909E-04 | 3.4585E-04 | -3.21501E-05 | -9.16956E-07 | 2.98564E-08 |
| 12 | -1.00186873 | 1.28019E-03 | -3.39587E-05 | 6.55577E-06 | 0 | 0 |
| 13 | -0.99008099 | 1.32067E-03 | -6.75471E-04 | 8.73598E-05 | -4.93107E-06 | 1.02536E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2905 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.984 | mm | 0.0639 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.8412 | mm | 0.0707 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.1972 | mm | 0.0336 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.7168 | mm | 0.0697 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.1643 | mm | 0.0493 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.1818 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
