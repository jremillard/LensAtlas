# Miniature camera lens, 6 elements, 4.61 mm, f/2.06

- lens: US9588318B2/embodiment-5
- source: US9588318B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 2.06
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.61 mm at f/2.06, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.416 | air | stop |
| 2 | 1.73 | 0.601 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.667 | 0.062 | air | asphere |
| 4 | 4.188 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.346 | 0.285 | air | asphere |
| 6 | 7.492 | 0.647 | 1.544 / 55.9 | element 3, asphere |
| 7 | -189.243 | 0.426 | air | asphere |
| 8 | -19.526 | 0.304 | 1.639 / 23.5 | element 4, asphere |
| 9 | 41.619 | 0.181 | air | asphere |
| 10 | 5.631 | 0.546 | 1.639 / 23.5 | element 5, asphere |
| 11 | 6.044 | 0.285 | air | asphere |
| 12 | 2.68 | 0.818 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.789 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.62599 | -1.09E-02 | -2.0836E-02 | 5.7545E-02 | -1.0391E-01 | 8.2912E-02 | -2.6496E-02 | 0 |
| 3 | -37.106 | -1.1351E-01 | 2.4102E-01 | -3.121E-01 | 2.7433E-01 | -1.4135E-01 | 2.847E-02 | 0 |
| 4 | -29.156 | -1.6068E-01 | 3.1515E-01 | -3.8742E-01 | 3.5022E-01 | -1.9895E-01 | 4.8655E-02 | 0 |
| 5 | -19.144 | 6.9451E-02 | -6.9465E-02 | 1.5484E-01 | -1.6026E-01 | 8.4917E-02 | -1.1622E-02 | 0 |
| 6 | -1 | -2.8674E-02 | 4.4531E-02 | -1.7894E-01 | 3.7934E-01 | -4.473E-01 | 2.7316E-01 | -6.376E-02 |
| 7 | 5 | -2.1459E-02 | 2.3335E-02 | -1.1893E-02 | -8.107E-02 | 1.3649E-01 | -8.8641E-02 | 2.2025E-02 |
| 8 | -5.9534 | -7.5656E-02 | 9.7229E-02 | -9.549E-02 | 3.4427E-02 | -1.5905E-03 | -2.9925E-03 | 0 |
| 9 | -7.8321 | -4.5283E-02 | -9.3254E-03 | 2.5329E-02 | -1.9816E-02 | 6.749E-03 | -8.4487E-04 | 0 |
| 10 | -59.144 | 1.008E-01 | -1.6142E-01 | 1.0155E-01 | -4.0367E-02 | 8.3204E-03 | -6.5668E-04 | 0 |
| 11 | -83.644 | 4.9526E-02 | -5.5982E-02 | 2.1728E-02 | -5.2047E-03 | 6.733E-04 | -3.4878E-05 | 0 |
| 12 | -1.5175 | -1.9498E-01 | 6.1356E-02 | -1.1823E-02 | 1.7931E-03 | -2.056E-04 | 1.4429E-05 | -4.3906E-07 |
| 13 | -2.8741 | -1.1956E-01 | 4.5005E-02 | -1.3326E-02 | 2.5463E-03 | -2.8665E-04 | 1.7327E-05 | -4.3304E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.81 | mm | 0.0705 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.26 | mm | 0.106 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.76 | mm | 0.166 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 85.1 | mm | 0.681 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.63 | mm | 0.117 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
