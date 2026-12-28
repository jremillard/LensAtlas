# Miniature camera lens, 6 elements, 4 mm, f/2

- lens: US9442274B2/embodiment-3
- source: US9442274B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 4 mm at f/2, with a half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air | stop |
| 2 | 1.914 | 0.75 | 1.535 / 55.7 | element 1, asphere |
| 3 | -31.629 | 0.131 | air | asphere |
| 4 | -18.832 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.919 | 0.576 | air | asphere |
| 6 | 10.614 | 0.278 | 1.535 / 55.7 | element 3, asphere |
| 7 | -5.371 | 0.231 | air | asphere |
| 8 | -1.111 | 0.369 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.573 | 0.05 | air | asphere |
| 10 | -28.67 | 0.615 | 1.65 / 21.4 | element 5, asphere |
| 11 | 394.393 | 0.05 | air | asphere |
| 12 | 1.414 | 0.8 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.213 | 0.6 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.441 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.80473 | -3.0266E-02 | 2.6216E-02 | -9.0351E-02 | 8.2186E-02 | -3.8137E-02 | -2.308E-03 | 0 |
| 3 | -1 | -6.2744E-02 | 8.5743E-04 | 5.2828E-02 | -1.4803E-01 | 1.1135E-01 | -3.0849E-02 | 0 |
| 4 | -1 | -9.0974E-02 | 1.079E-01 | 3.1441E-02 | -2.1698E-01 | 1.8287E-01 | -4.7714E-02 | 0 |
| 5 | 2.9016 | -4.0344E-02 | 6.9168E-02 | 7.0629E-02 | -2.0182E-01 | 1.5531E-01 | -4.4335E-02 | 0 |
| 6 | -1 | -3.3743E-02 | -1.2735E-01 | 3.3319E-01 | -6.2539E-01 | 4.698E-01 | -1.3206E-01 | 5.5536E-03 |
| 7 | -2.3161 | 5.1562E-02 | -1.2111E-01 | 2.0648E-01 | -3.2007E-01 | 2.1531E-01 | -5.9928E-02 | 6.44E-03 |
| 8 | -4.7199 | -7.6226E-02 | 1.174E-01 | -3.8702E-02 | 5.4138E-03 | -1.2597E-03 | 3.1798E-04 | 0 |
| 9 | -1.3152 | -3.616E-02 | 1.1398E-01 | -1.522E-01 | 1.3203E-01 | -5.7733E-02 | 1.1954E-02 | -9.3002E-04 |
| 10 | 3 | 1.9005E-02 | -3.1368E-02 | 7.8411E-03 | -2.7297E-03 | 3.3083E-04 | -9.8575E-06 | 0 |
| 11 | 3 | 1.6354E-02 | -2.5889E-02 | 8.9632E-03 | -2.7074E-03 | 6.2009E-04 | -8.4845E-05 | 4.661E-06 |
| 12 | -6.1367 | -5.5053E-02 | -1.4854E-02 | 1.191E-02 | -2.5305E-03 | 2.4035E-04 | -9.0266E-06 | 2.5281E-08 |
| 13 | -3.8699 | -4.5914E-02 | 7.6141E-03 | -5.6693E-04 | -8.3801E-05 | 2.9698E-05 | -3.1428E-06 | 1.1746E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.76 | mm | 0.0621 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.71 | mm | 0.0537 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.79 | mm | 0.0783 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -41.11 | mm | 0.329 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 41.19 | mm | 0.33 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A16 rows are lost in the patent text; which surfaces carry the values (6,
  7, 9, 11, 12, 13) was found from the sharpness of the image. A16 of surface 11 is printed
  4.6610E-08 and read as 4.6610E-06, as the other embodiments and the sharpness show.
