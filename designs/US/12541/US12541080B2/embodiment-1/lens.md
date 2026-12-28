# Telephoto lens, 4 elements, 18.32 mm, f/3.51

- lens: US12541080B2/embodiment-1
- source: US12541080B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.32
- f_number: 3.51
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein
a total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 18.32 mm at f/3.51, with a half field of 10.1 degrees.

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
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.747 | air | stop |
| 2 | 4.3884 | 1.583 | 1.545 / 56.1 | element 1, asphere |
| 3 | 57.8666 | 0.398 | air | asphere |
| 4 | -5.9346 | 1.144 | 1.614 / 25.6 | element 2, asphere |
| 5 | 47.619 | 1.71 | air | asphere |
| 6 | 2.3178 | 0.546 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.9684 | 0.469 | air | asphere |
| 8 | infinity | -0.168 | air |  |
| 9 | 3.8882 | 0.65 | 1.587 / 28.3 | element 4, asphere |
| 10 | 6.6288 | 6.411 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 5.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.303236 | 8.0790995E-04 | -1.7283105E-04 | 3.9300782E-05 | -9.4411008E-06 | 6.3695345E-07 | -6.6884454E-08 | 0 |
| 3 | 71.5903 | 5.1487495E-03 | -1.8332147E-03 | 6.7699688E-04 | -1.4501735E-04 | 1.3384844E-05 | -5.6258853E-07 | 8.4030127E-09 |
| 4 | -13.711 | 4.0849299E-03 | -9.7097813E-04 | 6.7556157E-04 | -1.9732311E-04 | 3.0946788E-05 | -2.5412272E-06 | 8.4154027E-08 |
| 5 | 99 | -1.1080185E-03 | 2.049422E-03 | -6.85957E-04 | 2.1170037E-04 | -4.4543034E-05 | 5.9006486E-06 | -3.3311415E-07 |
| 6 | -5.23153 | -2.3573376E-03 | -7.1725974E-04 | -1.7536603E-04 | 1.724655E-04 | -6.9399239E-05 | 1.4503167E-05 | -1.0644806E-06 |
| 7 | -5.58824 | -1.7760226E-02 | 5.4698675E-03 | -3.2419823E-03 | 1.5487065E-03 | -4.7852166E-04 | 8.0078389E-05 | -5.1943847E-06 |
| 9 | 1.75261 | -5.475533E-02 | 2.0958604E-02 | -9.3761139E-03 | 3.4236992E-03 | -9.0540697E-04 | 1.3620863E-04 | -8.5685714E-06 |
| 10 | 5.59218 | -1.2733366E-02 | 4.5008092E-03 | -1.4389313E-03 | 2.9089137E-04 | -5.5834487E-05 | 7.1099141E-06 | -4.113852E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.32 | mm | 0.0733 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.62 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.52 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -52.24 | mm | 0.418 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.72 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
