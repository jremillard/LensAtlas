# Miniature camera lens, 5 elements, 9.5 mm, f/2.57

- lens: US10379322B2/embodiment-10
- source: US10379322B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.5
- f_number: 2.57
- half_field_deg: 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.5 mm at f/2.57, with a half field of 16.2 degrees.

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
- Half field: 16.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.554 | air | stop |
| 2 | 2.935 | 0.867 | 1.544 / 55.9 | element 1, asphere |
| 3 | 26.991 | 0.32 | air | asphere |
| 4 | -5.234 | 0.389 | 1.614 / 26 | element 2, asphere |
| 5 | 3.033 | 0.416 | air | asphere |
| 6 | infinity | 0.196 | air |  |
| 7 | 3.092 | 0.859 | 1.639 / 23.3 | element 3, asphere |
| 8 | -8.086 | 0.04 | air | asphere |
| 9 | -54.926 | 0.598 | 1.544 / 56 | element 4, asphere |
| 10 | -2.724 | 0.04 | air | asphere |
| 11 | 10.792 | 0.403 | 1.614 / 26 | element 5, asphere |
| 12 | 1.77 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.8 | air |  |
| 15 | infinity | 2.967 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29562 | 2.7988E-03 | 3.1329E-03 | -3.296E-03 | 1.1305E-03 | -1.885E-04 | 0 | 0 |
| 3 | 83.085 | 1.2049E-02 | -1.6626E-03 | 1.7459E-03 | -1.5467E-03 | 2.2597E-04 | 0 | 0 |
| 4 | -64.819 | -1.1675E-01 | 1.4083E-01 | -8.1947E-02 | 2.6576E-02 | -4.6722E-03 | 3.5104E-04 | 0 |
| 5 | -6.0391 | -1.2272E-01 | 1.2862E-01 | -5.423E-02 | 5.9852E-03 | 3.0529E-03 | -1.0763E-03 | 1.0067E-04 |
| 7 | -2.9358 | -4.8415E-02 | -3.0483E-03 | 2.4868E-02 | -1.5539E-02 | 4.2983E-03 | -5.3561E-04 | 2.1576E-05 |
| 8 | -99 | 3.1104E-02 | -1.1789E-01 | 1.258E-01 | -6.8531E-02 | 2.0587E-02 | -3.2884E-03 | 2.2192E-04 |
| 9 | -99 | 7.6887E-02 | -1.5267E-01 | 1.4059E-01 | -6.7408E-02 | 1.7249E-02 | -2.3291E-03 | 1.3811E-04 |
| 10 | -28.83 | 4.793E-03 | -7.6366E-02 | 1.0349E-01 | -6.3044E-02 | 1.9828E-02 | -3.2068E-03 | 2.1316E-04 |
| 11 | -10.907 | 4.709E-02 | -1.7122E-01 | 2.2494E-01 | -1.5589E-01 | 5.9201E-02 | -1.1671E-02 | 9.3454E-04 |
| 12 | -10.414 | 8.8852E-02 | -1.4227E-01 | 1.5125E-01 | -1.0361E-01 | 4.2271E-02 | -9.2591E-03 | 8.3405E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.5 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.98 | mm | 0.0478 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.51 | mm | 0.0281 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
