# Telephoto lens, 5 elements, 21.34 mm, f/2.65

- lens: US12443014B2/embodiment-3
- source: US12443014B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.34
- f_number: 2.65
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 21.34 mm at f/2.65, with a half field of 10.2 degrees.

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
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.337 | air | stop |
| 2 | 6.2865 | 1.226 | 1.544 / 56 | element 1, asphere |
| 3 | 11.4635 | 0.06 | air | asphere |
| 4 | 6.7974 | 1.33 | 1.544 / 56 | element 2, asphere |
| 5 | -244.7252 | 0.089 | air | asphere |
| 6 | 60.5218 | 0.53 | 1.614 / 26 | element 3, asphere |
| 7 | 15.1142 | 0.06 | air | asphere |
| 8 | 3.3078 | 0.469 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.0367 | 0.901 | air | asphere |
| 10 | 7.8633 | 0.634 | 1.68 / 18.2 | element 5, asphere |
| 11 | 12.1579 | 1.518 | air | asphere |
| 12 | infinity | 0.73 | air |  |
| 13 | infinity | 13 | 1.517 / 64.2 |  |
| 14 | infinity | 1.286 | air |  |
| 15 | infinity | 0.333 | 1.516 / 64.1 |  |
| 16 | infinity | 1.478 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.276161 | 2.23735E-04 | -3.26946E-05 | -8.23694E-07 | -2.84446E-08 | 4.7923E-10 | 0 | 0 |
| 3 | -5.44859 | -7.62815E-05 | -3.85404E-05 | -3.7652E-07 | 2.63352E-08 | 6.16768E-10 | 3.47786E-11 | -1.3996E-12 |
| 4 | -3.8575 | 9.10025E-04 | 7.61465E-05 | 1.25984E-06 | -8.76838E-08 | 1.95457E-09 | 3.84796E-10 | -2.87912E-11 |
| 5 | -1 | 1.13108E-03 | 4.92313E-05 | 1.6456E-06 | 3.65748E-09 | -5.50406E-09 | -3.43984E-10 | 0 |
| 6 | -1 | 7.67425E-04 | 3.70412E-05 | -5.83961E-07 | 3.66029E-08 | 4.53141E-09 | -2.64579E-10 | 0 |
| 7 | 18.8216 | 4.83774E-03 | 2.38604E-05 | 8.27777E-06 | -2.97437E-07 | 6.21039E-08 | -6.7493E-09 | -2.45844E-10 |
| 8 | -2.93099 | -3.81804E-03 | 3.15972E-04 | 1.87676E-05 | -1.71858E-06 | 7.07146E-08 | -8.03043E-09 | -1.86367E-10 |
| 9 | -1.50155 | -4.41782E-03 | 3.35505E-04 | -3.32028E-05 | 3.05575E-06 | 1.44902E-08 | 1.70045E-08 | -3.02188E-09 |
| 10 | 3.56663 | 8.22129E-03 | -3.71551E-04 | -2.51927E-05 | 1.48688E-06 | -1.28067E-07 | 2.42748E-08 | 4.10847E-11 |
| 11 | 8.25838 | 5.14868E-03 | -8.79143E-05 | -7.25464E-06 | 1.05564E-06 | -2.0109E-07 | -2.60108E-08 | 5.35605E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.34 | mm | 0.0854 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 23.62 | mm | 0.189 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.18 | mm | 0.0974 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -32.97 | mm | 0.264 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.69 | mm | 0.0775 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 30.89 | mm | 0.247 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
