# Miniature camera lens, 6 elements, 4.03 mm, f/2

- lens: US9442274B2/embodiment-2
- source: US9442274B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.03 mm at f/2, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.242 | air | stop |
| 2 | 1.933 | 0.633 | 1.544 / 55.9 | element 1, asphere |
| 3 | -60.922 | 0.107 | air | asphere |
| 4 | 3.193 | 0.277 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.723 | 0.576 | air | asphere |
| 6 | -227.43 | 0.278 | 1.535 / 55.7 | element 3, asphere |
| 7 | -3.358 | 0.277 | air | asphere |
| 8 | -1.067 | 0.438 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.559 | 0.05 | air | asphere |
| 10 | -13.472 | 0.3 | 1.65 / 21.4 | element 5, asphere |
| 11 | -9.408 | 0.052 | air | asphere |
| 12 | 1.556 | 0.798 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.415 | 0.5 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.92977 | -2.4856E-02 | 2.3126E-02 | -8.1565E-02 | 7.7309E-02 | -3.8137E-02 | -5.3182E-04 | 0 |
| 3 | -1 | -4.681E-02 | 2.9468E-02 | 4.4285E-02 | -1.5581E-01 | 1.1532E-01 | -3.102E-02 | 0 |
| 4 | -1 | -1.5164E-01 | 1.0858E-01 | 5.0867E-02 | -2.2126E-01 | 1.6843E-01 | -3.7201E-02 | 0 |
| 5 | -3.9229 | -4.5415E-02 | 4.8394E-02 | 7.1507E-02 | -1.9443E-01 | 1.5349E-01 | -4.4335E-02 | 0 |
| 6 | -1 | -5.0628E-02 | -1.4861E-01 | 3.3021E-01 | -6.2121E-01 | 4.8154E-01 | -1.2887E-01 | -1.2055E-03 |
| 7 | 1 | 3.3218E-02 | -1.118E-01 | 2.0947E-01 | -3.1867E-01 | 2.1789E-01 | -5.8375E-02 | 6.2635E-03 |
| 8 | -4.8948 | -4.9471E-02 | 1.1764E-01 | -4.105E-02 | 5.4138E-03 | -1.5332E-03 | 3.8277E-04 | 0 |
| 9 | -1.3152 | -3.2022E-02 | 1.1363E-01 | -1.5061E-01 | 1.3216E-01 | -5.7824E-02 | 1.1907E-02 | -9.3346E-04 |
| 10 | 3 | 8.1197E-03 | -1.6748E-02 | 7.8411E-03 | -1.8589E-03 | 1.0927E-04 | -1.1293E-05 | 0 |
| 11 | 1.8346 | 1.8115E-02 | -1.9357E-02 | 9.2521E-03 | -2.8067E-03 | 5.728E-04 | -9.0275E-05 | 7.357E-06 |
| 12 | -7.7814 | -5.5288E-02 | -1.4939E-02 | 1.1897E-02 | -2.5324E-03 | 2.4055E-04 | -9.0366E-06 | 2.8116E-08 |
| 13 | -4.2385 | -5.4483E-02 | 7.5113E-03 | -6.1559E-04 | -9.2821E-05 | 2.8919E-05 | -3.1309E-06 | 1.4352E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.22 | mm | 0.0498 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.37 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.06 | mm | 0.0725 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 46.65 | mm | 0.373 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 28.83 | mm | 0.231 | printed | TABLE-US-00003 or the text next to it |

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
  7, 9, 11, 12, 13) was found from the sharpness of the image.
