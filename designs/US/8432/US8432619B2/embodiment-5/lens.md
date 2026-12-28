# Miniature camera lens, 6 elements, 5.56 mm, f/3.4

- lens: US8432619B2/embodiment-5
- source: US8432619B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- f_number: 3.4
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.56 mm at f/3.4, with a
half field of 31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7995 | 1.3 | 1.543 / 56.5 | element 1, asphere |
| 2 | -168.8039 | 0.072 | air | asphere |
| 3 | 1.84235 | 0.344 | 1.633 / 23.4 | element 2, asphere |
| 4 | 1.03567 | 0.433 | air | asphere |
| 5 | 3.7001 | 0.801 | 1.543 / 56.5 | element 3, asphere |
| 6 | -2.29883 | -0.083 | air | asphere |
| 7 | infinity | 0.797 | air | stop |
| 8 | 3.214 | 0.313 | 1.633 / 23.4 | element 4, asphere |
| 9 | 2.19602 | 0.389 | air | asphere |
| 10 | -7.1486 | 0.55 | 1.543 / 56.5 | element 5, asphere |
| 11 | -7.4508 | 0.498 | air | asphere |
| 12 | -1.62522 | 0.7 | 1.535 / 56.3 | element 6, asphere |
| 13 | -3.1207 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.78207 | -2.19812E-02 | -4.61785E-03 | 1.99133E-05 | 3.27875E-04 | -1.50194E-05 | -3.7902E-06 | 0 |
| 2 | 20.7088 | -4.37846E-02 | 8.76649E-03 | -8.60805E-04 | 1.18858E-04 | 0 | 0 | 0 |
| 3 | -0.0395486 | -7.12648E-02 | -4.90498E-03 | 5.22638E-03 | -1.03347E-02 | 0 | 0 | 0 |
| 4 | 0.106476 | -1.383E-01 | -7.84759E-02 | 6.57157E-02 | -1.03014E-01 | 0 | 0 | 0 |
| 5 | 2.55284 | -3.13721E-02 | -4.6313E-02 | 1.86286E-01 | -2.44232E-01 | 1.6942E-01 | 0 | 0 |
| 6 | -2.40679 | -1.0922E-01 | 2.27852E-02 | -1.71297E-02 | 4.40879E-03 | 0 | 0 | 0 |
| 8 | 5.40005 | -2.32848E-01 | 1.04631E-02 | -3.25399E-02 | 6.7725E-02 | -6.95135E-02 | 2.67203E-02 | 0 |
| 9 | 0.547247 | -1.71636E-01 | 1.36403E-02 | 3.38555E-02 | -3.16638E-02 | 1.39916E-02 | -2.4881E-03 | 0 |
| 10 | -1.19165 | -1.48136E-02 | -1.48872E-02 | 6.85556E-03 | 2.61209E-03 | 1.11241E-03 | -1.01343E-03 | 8.84572E-05 |
| 11 | 6.93312 | -4.06792E-03 | -2.67028E-02 | 7.6604E-03 | -2.17598E-04 | 0 | 0 | 0 |
| 12 | -0.36228 | 1.09658E-01 | -1.77479E-02 | 4.63129E-03 | -3.48722E-04 | -4.94294E-05 | 0 | 0 |
| 13 | -12.6944 | -9.65406E-02 | 2.46331E-02 | 2.55174E-03 | -2.06257E-03 | 3.76375E-04 | -3.33796E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.0222 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.86 | mm | 0.0549 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.48 | mm | 0.0358 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.74 | mm | 0.0219 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.44 | mm | 0.0995 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -902.92 | mm | 7.22 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.58 | mm | 0.0606 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
