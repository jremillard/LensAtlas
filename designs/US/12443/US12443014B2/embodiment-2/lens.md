# Telephoto lens, 5 elements, 22.88 mm, f/2.8

- lens: US12443014B2/embodiment-2
- source: US12443014B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.88
- f_number: 2.8
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 22.88 mm at f/2.8, with a half field of 9.5 degrees.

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
- Half field: 9.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.772 | air | stop |
| 2 | 10.8291 | 0.932 | 1.544 / 56 | element 1, asphere |
| 3 | 72.2629 | 0.06 | air | asphere |
| 4 | 7.999 | 1.682 | 1.544 / 56 | element 2, asphere |
| 5 | -99.9862 | 0.268 | air | asphere |
| 6 | -150.5424 | 0.53 | 1.614 / 26 | element 3, asphere |
| 7 | 28.1562 | 0.06 | air | asphere |
| 8 | 6.3471 | 0.844 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.7175 | 0.54 | air | asphere |
| 10 | 6.251 | 0.925 | 1.68 / 18.2 | element 5, asphere |
| 11 | 10.8505 | 1.497 | air | asphere |
| 12 | infinity | 0.73 | air |  |
| 13 | infinity | 16 | 1.517 / 64.2 |  |
| 14 | infinity | 1.286 | air |  |
| 15 | infinity | 0.333 | 1.516 / 64.1 |  |
| 16 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.401386 | 8.18243E-05 | -1.61713E-05 | 2.77923E-07 | 1.14197E-08 | 1.34004E-10 | 0 | 0 |
| 3 | -16.7469 | 1.36675E-04 | -6.77177E-06 | 1.75006E-07 | 1.53626E-08 | 2.59226E-10 | -2.9502E-11 | 4.65264E-13 |
| 4 | -2.55537 | 5.27502E-04 | 9.02492E-06 | 5.09654E-07 | -7.92795E-08 | 7.90484E-10 | 2.15657E-10 | -8.68532E-12 |
| 5 | -99 | -9.41896E-05 | 6.61456E-06 | 1.50623E-07 | 2.43775E-08 | -7.72804E-10 | -8.07556E-12 | 0 |
| 6 | -99 | -1.78838E-05 | 1.96518E-05 | -5.98939E-09 | 2.16522E-09 | 5.02417E-10 | 1.83898E-11 | 0 |
| 7 | 45.1691 | 1.53497E-03 | -7.00012E-05 | 4.93953E-06 | -8.59909E-07 | 6.03723E-08 | -6.03907E-10 | -5.93394E-11 |
| 8 | -5.0625 | -3.36825E-03 | 2.34443E-04 | 1.06659E-05 | -1.99261E-06 | 1.0997E-07 | -1.99719E-09 | -3.46376E-11 |
| 9 | -1.12761 | -3.73143E-03 | 2.53025E-04 | -1.59255E-05 | 3.07888E-06 | -7.34922E-08 | -9.80743E-09 | 3.28574E-10 |
| 10 | 1.72767 | 5.52862E-03 | -2.71938E-04 | -2.28692E-05 | 3.70795E-06 | -1.77682E-07 | -6.40094E-10 | 1.46652E-10 |
| 11 | 4.30952 | 3.90632E-03 | -1.39545E-05 | 4.67559E-06 | -6.78343E-07 | -1.38465E-07 | 1.89143E-08 | -4.87826E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.88 | mm | 0.0915 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 23.29 | mm | 0.186 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.69 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -38.6 | mm | 0.309 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.18 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.05 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
