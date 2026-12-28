# Miniature camera lens, 5 elements, 6.2 mm, f/2.9

- lens: US9557524B2/embodiment-3
- source: US9557524B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.9
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 6.2 mm at f/2.9, with a
half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5897 | 0.564 | 1.569 / 71.3 | element 1, asphere |
| 2 | 2.01503 | 0.449 | air | asphere |
| 3 | infinity | 0.322 | air | stop |
| 4 | 12.3611 | 1.086 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.0727 | 1.237 | air | asphere |
| 6 | -2.9252 | 1.089 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.14058 | 0.421 | air | asphere |
| 8 | -0.85737 | 0.846 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.91596 | 0.187 | air | asphere |
| 10 | 2.28604 | 1.718 | 1.544 / 55.9 | element 5, asphere |
| 11 | 16.1031 | 1.6 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 1.651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0451369 | -3.67124E-03 | -1.57425E-03 | 8.34654E-04 | -4.41915E-05 | 0 | 0 |
| 2 | 1.69345 | -1.9939E-02 | -2.78258E-02 | 2.24431E-02 | -1.46176E-02 | 0 | 0 |
| 4 | 1 | -1.00541E-02 | -5.98049E-03 | 5.28213E-03 | 2.16357E-03 | -6.37017E-04 | 0 |
| 5 | 0.398751 | -1.52415E-02 | -3.73591E-03 | 1.69638E-03 | 9.20851E-04 | -1.03587E-03 | 4.46123E-04 |
| 6 | 0.981615 | -1.11877E-02 | 5.18544E-04 | 1.69243E-04 | 2.85586E-04 | 0 | 0 |
| 7 | -0.143769 | -8.46543E-03 | -1.12277E-03 | 3.20316E-04 | 2.46112E-05 | 0 | 0 |
| 8 | -1.95542 | -4.38015E-02 | 1.02017E-02 | -8.09905E-04 | 0 | 0 | 0 |
| 9 | -1.05335 | 1.32906E-02 | -1.09613E-03 | 2.07161E-04 | 6.54332E-06 | -4.40947E-06 | 2.85987E-07 |
| 10 | -6.21581 | -1.52115E-03 | 4.08234E-04 | -1.70656E-04 | 1.9471E-05 | -9.20358E-07 | 0 |
| 11 | -69.4168 | -1.17116E-03 | -1.25816E-04 | -4.42654E-05 | 5.45171E-06 | -2.49597E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.78 | mm | 0.198 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.64 | mm | 0.0371 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.85 | mm | 0.0788 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.52 | mm | 0.0282 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
