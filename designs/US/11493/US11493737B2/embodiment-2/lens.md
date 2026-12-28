# Wide-angle lens, 7 elements, 6.395 mm, f/1.4

- lens: US11493737B2/embodiment-2
- source: US11493737B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.395
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.395 mm at
f/1.4, with a half field of 50 degrees.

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
- Half field: 49.9998 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.618471181 | 0.441 | 2.001 / 29.13 | element 1, asphere |
| 2 | -24.86156152 | -0.131 | air | asphere |
| 3 | infinity | 0.179 | air | stop |
| 4 | -432.7166802 | 0.216 | 1.583 / 30.2 | element 2, asphere |
| 5 | 6.211919599 | 0.767 | air | asphere |
| 6 | -52.72204695 | 0.311 | 1.661 / 20.4 | element 3, asphere |
| 7 | 16.68296883 | 0.05 | air | asphere |
| 8 | 12.59511741 | 2.304 | 1.565 / 58 | element 4, asphere |
| 9 | -4.967558536 | 1.236 | air | asphere |
| 10 | -2.808731413 | 1.545 | 1.565 / 58 | element 5, asphere |
| 11 | -2.643138591 | 0.05 | air | asphere |
| 12 | 37.54058936 | 0.578 | 1.64 / 23.3 | element 6, asphere |
| 13 | -6.025577081 | 0.05 | air | asphere |
| 14 | 4.675086583 | 0.904 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.857980678 | 1.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.515672E-03 | -9.793959E-05 | -1.21414E-04 | 1.094388E-05 |
| 2 | 0 | 3.222128E-03 | -8.774391E-04 | -7.530876E-06 | 4.78714E-06 |
| 4 | 0 | 5.981639E-03 | -5.732172E-04 | 5.617946E-05 | -1.075006E-06 |
| 5 | 0 | -5.857957E-03 | 1.261473E-04 | -6.336189E-05 | -1.547612E-06 |
| 6 | 0 | 2.278942E-03 | -2.349167E-03 | 1.900883E-04 | -1.404849E-05 |
| 7 | 0 | 3.419243E-03 | -1.981604E-03 | 2.483727E-04 | -1.205946E-05 |
| 8 | -50 | 2.055166E-04 | -5.498487E-04 | 9.252405E-05 | -5.923414E-06 |
| 9 | 0.6281703 | -3.088031E-03 | 3.950284E-04 | -3.777554E-05 | 3.078891E-06 |
| 10 | -1.074549 | 2.235962E-03 | 1.735728E-04 | 2.36932E-06 | -2.571639E-07 |
| 11 | -2.641517 | -4.555544E-03 | 4.53199E-04 | -2.854883E-05 | 7.240814E-07 |
| 12 | -26.53801 | -3.717478E-03 | 5.439178E-05 | -1.260243E-06 | 4.325807E-08 |
| 13 | -50 | -3.244719E-03 | 4.891966E-05 | 5.820044E-06 | -1.431215E-07 |
| 14 | -5.557222 | -4.605976E-03 | 8.999759E-05 | -4.94978E-07 | -1.929266E-08 |
| 15 | -3.653961 | -2.821213E-03 | 7.587529E-05 | -1.177152E-06 | 3.458214E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3952 | mm | 0.0256 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.93 | mm | 0.0554 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.44 | mm | 0.0835 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.972 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.599 | mm | 0.0528 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.075 | mm | 0.145 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.093 | mm | 0.0647 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.305 | mm | 0.0424 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful value** `f_element3` (calculated -19.1381): printed -18.972 vs -19.138 from the data;
  matches n about 1.667 instead of the printed 1.661.
- **Doubtful value** `f_element7` (calculated -5.34763): -5.305 vs -5.348 (0.8%), same firm's
  apparent n=1.667 for the 1.661 material.
