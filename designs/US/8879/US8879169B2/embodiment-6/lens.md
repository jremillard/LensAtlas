# Miniature camera lens, 3 elements, 1.64 mm, f/2.65

- lens: US8879169B2/embodiment-6
- source: US8879169B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.64
- f_number: 2.65
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.64 mm at f/2.65, with a half field
of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.037 | air | stop |
| 2 | 0.798 | 0.545 | 1.514 / 56.8 | element 1, asphere |
| 3 | 15.728 | 0.17 | air | asphere |
| 4 | -0.559 | 0.181 | 1.633 / 23.4 | element 2, asphere |
| 5 | -1.1 | 0.03 | air | asphere |
| 6 | 0.607 | 0.535 | 1.514 / 56.8 | element 3, asphere |
| 7 | 0.9 | 0.2 | air | asphere |
| 8 | infinity | 0.1 | 1.491 / 52.6 |  |
| 9 | infinity | 0.05 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -12.826 | 3.0011E+00 | -2.3432E+01 | 1.7258E+02 | -7.0543E+02 | 4.8799E+02 | 0 |
| 3 | 0 | 1.2978E-01 | -1.2237E+01 | 5.3713E+01 | -2.544E+02 | 1.6541E+02 | 0 |
| 4 | 0.42639 | 4.9898E+00 | -4.5047E+01 | 2.3387E+02 | -4.7041E+02 | 1.0946E+02 | 0 |
| 5 | -2.4585 | -7.6669E-01 | 3.1551E+00 | -1.7702E+01 | 1.7629E+02 | -3.4664E+02 | 0 |
| 6 | -9.3206 | -9.1142E-01 | 2.0806E+00 | -2.0438E+00 | 8.1875E-01 | 4.7063E-02 | -1.3014E-01 |
| 7 | -5.5852 | -2.8255E-01 | 1.9539E-01 | 6.9216E-02 | -2.6072E-01 | 2.0213E-01 | -6.0054E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.64 | mm | 0.00656 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00015 or the text next to it |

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
