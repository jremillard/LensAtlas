# Miniature camera lens, 5 elements, 2.9 mm, f/2.6

- lens: US8675289B2/embodiment-7
- source: US8675289B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.6
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.9 mm at f/2.6, with a
half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.74236 | 0.386 | 1.569 / 71.3 | element 1, asphere |
| 2 | -21.2766 | 0.009 | air | asphere |
| 3 | infinity | 0.207 | air | stop |
| 4 | -19.2308 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.5193 | 0.098 | air | asphere |
| 6 | 9.6596 | 0.473 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.31184 | 0.369 | air | asphere |
| 8 | -0.65205 | 0.27 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.80501 | 0.201 | air | asphere |
| 10 | 2.08289 | 0.637 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.97706 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.804838 | -2.15674E-02 | 4.32428E-02 | -4.41256E-01 | 9.73009E-01 | -1.62197E+00 | 4.71925E-01 | 0 |
| 2 | -26 | -9.9055E-02 | 7.13636E-02 | -3.8149E-01 | 6.09876E-02 | -2.06564E+00 | 4.9954E+00 | 0 |
| 4 | -1 | -3.82036E-01 | 6.74312E-01 | -1.79733E+00 | 1.2306E+00 | 2.11848E-01 | -1.1894E+00 | 0 |
| 5 | -30 | -2.89257E-01 | 3.70833E-01 | -6.3563E-01 | -1.65357E-01 | -6.36863E-03 | 8.98268E-01 | 0 |
| 6 | -30 | -3.0312E-01 | 4.70795E-02 | 6.20969E-01 | -2.57158E-01 | -1.60116E+00 | 3.08438E+00 | -1.47116E+00 |
| 7 | 0.828413 | 5.58115E-02 | -4.13017E-02 | 1.18693E-01 | 6.9296E-01 | -5.14586E-01 | 6.36891E-02 | 0 |
| 8 | -2.47905 | 1.32276E-01 | -7.62146E-01 | 1.35745E+00 | -1.20096E+00 | 2.05961E-01 | 4.09716E-01 | -4.66848E-01 |
| 9 | -0.721723 | 4.33944E-01 | -3.83703E-01 | 1.23731E-01 | 2.17578E-01 | -1.15484E-01 | -1.54439E-01 | 1.24575E-01 |
| 10 | -29.969 | -2.80575E-01 | 8.71978E-02 | -4.74453E-02 | 1.35489E-02 | 5.19158E-03 | -8.87857E-04 | -1.58957E-04 |
| 11 | -7.15911 | -1.13394E-01 | 4.94929E-02 | -2.22615E-02 | 5.7569E-03 | -9.08236E-04 | 7.23691E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.23 | mm | 0.138 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
