# Miniature camera lens, 6 elements, 6.32 mm, f/2.95

- lens: US9488808B1/embodiment-3
- source: US9488808B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.32
- f_number: 2.95
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.32 mm at f/2.95, with a half field of 24.3 degrees.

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
- Half field: 24.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.374 | air | stop |
| 2 | 1.666 | 0.678 | 1.544 / 55.9 | element 1, asphere |
| 3 | 128.006 | 0.058 | air | asphere |
| 4 | 18.721 | 0.33 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.127 | 0.297 | air | asphere |
| 6 | 10.989 | 0.512 | 1.65 / 21.4 | element 3, asphere |
| 7 | 44.874 | 0.137 | air | asphere |
| 8 | -55.952 | 0.305 | 1.535 / 55.7 | element 4, asphere |
| 9 | 5.939 | 0.35 | air | asphere |
| 10 | 10.073 | 0.473 | 1.614 / 25.6 | element 5, asphere |
| 11 | 14.648 | 1.572 | air | asphere |
| 12 | -2.65 | 0.483 | 1.535 / 55.7 | element 6, asphere |
| 13 | -6.36 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.8926 | 1.5513E-01 | -9.2786E-02 | 6.4811E-02 | -2.7874E-02 | 4.1702E-03 | -7.4284E-04 | 0 |
| 3 | -90 | -1.0983E-01 | 3.5001E-01 | -5.1777E-01 | 3.9711E-01 | -1.5903E-01 | 2.561E-02 | 0 |
| 4 | 9.9788 | -1.676E-01 | 5.2862E-01 | -7.5912E-01 | 6.1176E-01 | -2.6306E-01 | 4.5981E-02 | 0 |
| 5 | 7.7802 | -1.592E-01 | 3.5611E-01 | -3.7882E-01 | 2.2541E-01 | 8.7241E-02 | -1.4784E-01 | 0 |
| 6 | 89.282 | -1.4218E-01 | 2.012E-01 | -2.2099E-02 | 1.6488E-02 | -2.1009E-03 | -2.2128E-02 | 0 |
| 7 | 90 | -1.9047E-01 | 3.183E-01 | -1.5281E-01 | -6.0484E-02 | 2.4016E-01 | -1.3103E-01 | 0 |
| 8 | 90 | -1.9565E-01 | 4.8597E-01 | -5.5848E-01 | 2.771E-01 | 3.261E-02 | -5.5172E-02 | 0 |
| 9 | -45.413 | -1.1113E-01 | 4.1151E-01 | -5.5621E-01 | 4.0238E-01 | -1.5222E-01 | 2.5697E-02 | 0 |
| 10 | 61.259 | -2.1663E-01 | 1.7081E-01 | -9.1516E-02 | 2.5964E-02 | -4.0975E-03 | -1.2688E-03 | 0 |
| 11 | 73.183 | -1.2277E-01 | 9.0472E-02 | -5.5362E-02 | 3.3813E-02 | -1.5061E-02 | 3.5288E-03 | -3.4536E-04 |
| 12 | 0.15394 | -1.0998E-01 | 1.0696E-01 | -6.1176E-02 | 1.918E-02 | -2.9561E-03 | 1.9352E-04 | -2.3804E-06 |
| 13 | -4.942 | -1.2545E-01 | 9.0335E-02 | -4.0521E-02 | 9.7552E-03 | -1.1967E-03 | 4.7395E-05 | 2.1813E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.32 | mm | 0.0253 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.83 | mm | 0.0466 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.27 | mm | 0.178 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.02 | mm | 0.0802 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 50.53 | mm | 0.404 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.89 | mm | 0.0711 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
