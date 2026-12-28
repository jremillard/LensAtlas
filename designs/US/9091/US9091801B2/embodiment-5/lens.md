# Miniature camera lens, 5 elements, 3.92 mm, f/2.6

- lens: US9091801B2/embodiment-5
- source: US9091801B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.92 mm at f/2.6, with a half field
of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.832 | 0.387 | 1.544 / 55.9 | element 1, asphere |
| 2 | -36.094 | -0.06 | air | asphere |
| 3 | infinity | 0.161 | air | stop |
| 4 | -2.418 | 0.368 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.1 | 0.1 | air | asphere |
| 6 | 4.53 | 0.265 | 1.65 / 21.4 | element 3, asphere |
| 7 | 1.951 | 0.596 | air | asphere |
| 8 | 2.699 | 0.428 | 1.53 / 55.8 | element 4, asphere |
| 9 | 2.88 | 0.63 | air | asphere |
| 10 | 1.83 | 0.7 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.379 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.1014 | -1.1004E-02 | 3.7853E-02 | -4.3381E-01 | 6.0634E-01 | -4.5272E-01 | -2.9834E-02 |
| 2 | -1 | -2.2755E-01 | -6.7086E-02 | 9.3609E-01 | -1.902E+00 | 1.3292E+00 | -2.6657E-01 |
| 4 | 6.8431 | -4.1998E-02 | 4.1685E-01 | 2.3565E-01 | -1.3776E+00 | 1.3281E+00 | 0 |
| 5 | -0.39023 | 1.9485E-01 | 1.0949E-01 | -4.3573E-01 | 1.778E-01 | 7.0013E-02 | 0 |
| 6 | 8.9079 | 3.8034E-02 | 6.6605E-03 | -2.6444E-01 | 2.7375E-01 | -6.2446E-02 | 0 |
| 7 | -8.6399 | 1.8476E-03 | 1.0134E-01 | -1.0977E-01 | -3.8237E-02 | 1.8304E-01 | -8.0437E-02 |
| 8 | -1 | -8.9555E-02 | 7.9781E-02 | -7.5825E-02 | 4.6667E-02 | -2.3305E-02 | 4.9806E-03 |
| 9 | 0.78322 | -1.5621E-01 | 1.2974E-01 | -6.1108E-02 | 9.4121E-03 | 9.3642E-04 | -3.2235E-04 |
| 10 | -0.61912 | -2.2396E-01 | 2.0621E-02 | 1.3768E-02 | -3.157E-03 | -6.0699E-05 | 3.9009E-05 |
| 11 | -0.83543 | -2.0848E-01 | 6.493E-02 | -1.8261E-02 | 3.4026E-03 | -3.5848E-04 | 1.5405E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.2 | mm | 0.138 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 44.61 | mm | 0.357 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.8 | mm | 0.182 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
