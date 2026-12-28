# Miniature camera lens, 5 elements, 1.29 mm, f/1.63

- lens: US9335514B2/embodiment-5
- source: US9335514B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 1.63
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.29 mm at f/1.63, with a half field of 42.1 degrees.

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
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.644 | 0.476 | 1.639 / 23.5 | element 1, asphere |
| 2 | 8.5 | 0.312 | air | asphere |
| 3 | infinity | 0.012 | air | stop |
| 4 | -74.1 | 0.42 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.476 | 0.03 | air | asphere |
| 6 | -100 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.425 | 0.05 | air | asphere |
| 8 | -3.504 | 0.588 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.503 | 0.03 | air | asphere |
| 10 | 0.739 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.382 | 0.375 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -29.497 | 2.7833E-01 | -5.4856E-02 | -8.9979E-02 | 5.1953E-01 | -6.2954E-01 | 3.4389E-01 | 0 |
| 2 | -51.09 | 6.9815E-01 | -9.9028E-02 | 3.9494E-01 | -1.0902E+01 | 6.9141E+01 | -9.6443E+01 | 0 |
| 4 | -57.05 | 4.5017E-02 | 1.1354E+00 | -4.8471E+01 | 3.5124E+02 | -1.1173E+03 | 0 | 0 |
| 5 | -1.6163 | -3.6716E+00 | 2.7424E+01 | -1.7338E+02 | 5.4649E+02 | -6.7304E+02 | 0 | 0 |
| 6 | 21.746 | -4.6552E+00 | 2.5805E+01 | -1.6483E+02 | 5.4611E+02 | -6.2592E+02 | 0 | 0 |
| 7 | 4.5447 | -3.4134E-01 | -3.6993E+00 | 8.2475E+00 | -6.3547E+00 | 0 | 0 | 0 |
| 8 | 9.0683 | 1.963E+00 | -8.7816E+00 | 1.1679E+01 | 3.9415E+01 | -1.6757E+02 | 2.3775E+02 | -1.2591E+02 |
| 9 | -4.8148 | -2.4201E+00 | 1.2607E+01 | -4.7144E+01 | 1.0854E+02 | -1.23E+02 | 5.3508E+01 | 0 |
| 10 | -5.338 | -5.8775E-01 | 7.4575E-01 | -2.4906E+00 | 6.4376E+00 | -9.0807E+00 | 6.6249E+00 | -1.9314E+00 |
| 11 | -3.2167 | -6.2816E-01 | 1.1652E+00 | -2.235E+00 | 3.1513E+00 | -2.7699E+00 | 1.3188E+00 | -2.5778E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 43.29 | mm | 0.346 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
