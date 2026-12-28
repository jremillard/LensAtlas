# Miniature camera lens, 6 elements, 4.106 mm, f/2.2

- lens: US10712534B2/embodiment-1
- source: US10712534B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.106
- f_number: 2.2
- half_field_deg: 43.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.106 mm at f/2.2, with a half field of
43.76 degrees.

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
- Half field: 43.755 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop in the patent, stop |
| 2 | 2.072 | 0.432 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 23.499 | 0.054 | air | 2 in the patent, asphere |
| 4 | 5.534 | 0.217 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 3.444 | 0.315 | air | 4 in the patent, asphere |
| 6 | -4.475 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -8.444 | 0.181 | air | 6 in the patent, asphere |
| 8 | 13.196 | 0.426 | 1.7292 / 54.68 | 7 in the patent, element 4, asphere |
| 9 | -33.343 | 0.737 | air | 8 in the patent, asphere |
| 10 | 10.968 | 0.626 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.11 | 0.881 | air | 10 in the patent, asphere |
| 12 | -1.947 | 0.219 | 1.713 / 53.94 | 11 in the patent, element 6, asphere |
| 13 | 7.324 | 0.137 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.090255 | -2.2887E-03 | 3.2237E-04 | -2.054E-02 | 7.4833E-03 | 9.1015E-04 | -1.832E-03 | -1.2638E-03 |
| 3 | 2.3421 | 4.5258E-03 | -3.3532E-02 | 1.8732E-02 | -2.5572E-03 | -1.1934E-03 | -5.7012E-04 | 2.0712E-03 |
| 4 | -10.341 | -1.1531E-02 | -1.5228E-02 | 1.3544E-02 | 1.5539E-02 | 1.4976E-03 | -1.486E-03 | -1.7563E-03 |
| 5 | 1.5186 | -5.0231E-02 | -1.5239E-02 | -6.652E-03 | 2.2499E-03 | 5.8759E-03 | 1.9551E-03 | -1.7813E-03 |
| 6 | 12.66 | -2.1028E-02 | 2.8943E-02 | -2.1268E-02 | -4.1098E-04 | 2.2599E-03 | 1.4029E-03 | 4.1277E-03 |
| 7 | 38.968 | -2.1927E-02 | 6.9724E-02 | 1.3177E-02 | -1.1901E-02 | 1.1446E-03 | -4.6297E-03 | 2.9537E-03 |
| 8 | -12.455 | -1.0143E-01 | 4.2453E-02 | -1.3102E-03 | -3.509E-04 | 5.6182E-04 | -3.9876E-04 | 1.3314E-04 |
| 9 | 32.828 | -8.6966E-02 | 9.7423E-03 | -2.5282E-03 | 2.6259E-03 | -9.2783E-04 | 4.7694E-05 | 2.3367E-04 |
| 10 | -7.6643 | -2.1945E-02 | 6.0395E-03 | -3.4257E-03 | 3.0193E-04 | 6.3824E-06 | 3.8318E-06 | 5.0075E-08 |
| 11 | -0.47342 | 3.9475E-02 | 3.0679E-03 | -1.8151E-03 | 2.4804E-04 | -2.9188E-06 | -9.5852E-07 | -1.0337E-07 |
| 12 | -4.4392 | -3.3439E-02 | 6.2792E-03 | 1.1858E-04 | -6.6406E-05 | -5.9587E-06 | 1.2692E-06 | -4.6231E-08 |
| 13 | 4.4063 | -3.3861E-02 | 3.9675E-03 | -2.8386E-04 | 6.4768E-06 | -4.1095E-06 | 7.5031E-07 | -3.9567E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.106 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.755 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
