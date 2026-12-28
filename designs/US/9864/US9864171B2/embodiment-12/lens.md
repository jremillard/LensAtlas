# Miniature camera lens, 5 elements, 6.31 mm, f/2.9

- lens: US9864171B2/embodiment-12
- source: US9864171B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.31
- f_number: 2.9
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.31 mm at f/2.9, with a half field of 20.5 degrees.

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
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.632 | 0.755 | 1.535 / 55.7 | element 1, asphere |
| 2 | 13.257 | 0.093 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 5.707 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.086 | 0.357 | air | asphere |
| 6 | 14.345 | 0.51 | 1.65 / 21.4 | element 3, asphere |
| 7 | -36.287 | 1.491 | air | asphere |
| 8 | 2.398 | 0.359 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.444 | 0.377 | air | asphere |
| 10 | -6.488 | 0.989 | 1.608 / 25.7 | element 5, asphere |
| 11 | -6.048 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.31485 | 2.0084E-03 | 1.3223E-03 | -1.034E-02 | 9.4208E-03 | -6.8221E-03 | 0 | 0 |
| 2 | 39.838 | -9.6194E-02 | 2.261E-01 | -2.5326E-01 | 9.1522E-02 | 1.0514E-02 | -1.0716E-02 | 0 |
| 4 | 27.503 | -2.7778E-01 | 9.155E-01 | -1.2984E+00 | 9.576E-01 | -3.6227E-01 | 4.0832E-02 | 0 |
| 5 | 0.020935 | -2.5094E-01 | 9.7823E-01 | -1.3545E+00 | 1.1972E+00 | -4.623E-01 | 0 | 0 |
| 6 | -90 | -1.1137E-01 | 8.4502E-02 | 3.0266E-01 | -6.2525E-01 | 6.1337E-01 | -2.3488E-01 | 0 |
| 7 | 90 | -6.6429E-02 | 6.1291E-02 | 6.612E-02 | -1.5674E-01 | 1.5862E-01 | -6.1417E-02 | 0 |
| 8 | -15.671 | -1.4882E-01 | -4.2466E-02 | 5.1917E-02 | -8.8472E-03 | -2.9685E-03 | 1.8858E-03 | -4.9013E-04 |
| 9 | -5.8371 | -1.193E-01 | 1.829E-03 | 4.3888E-02 | -3.0555E-02 | 9.9863E-03 | -1.6044E-03 | 8.9846E-05 |
| 10 | -18.068 | -6.3783E-02 | 9.2746E-02 | -5.0081E-02 | 1.3103E-02 | -2.0538E-03 | 2.072E-04 | -1.1354E-05 |
| 11 | -81.599 | -9.5514E-02 | 6.834E-02 | -2.2359E-02 | 3.5701E-03 | -2.7202E-04 | 3.3197E-06 | 8.2454E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.31 | mm | 0.0252 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.89 | mm | 0.127 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.81 | mm | 0.0625 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 79.32 | mm | 0.635 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
