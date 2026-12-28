# Miniature camera lens, 5 elements, 5.63 mm, f/2.8

- lens: US8547649B2/embodiment-3
- source: US8547649B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.63
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Newmax Technology Co., Ltd. from the patent "Five-piece optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 5.63 mm at f/2.8, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | 2.934507 | 1.251576 | 1.531 / 56 | element 1, asphere |
| 3 | -3.65097 | 0.057732 | air | asphere |
| 4 | -43.3973 | 0.387851 | 1.607 / 27 | element 2, asphere |
| 5 | 3.57248 | 0.77182 | air | asphere |
| 6 | -2.35536 | 0.73188 | 1.514 / 57 | element 3, asphere |
| 7 | -1.63916 | 0.06 | air | asphere |
| 8 | -13.3022 | 0.563425 | 1.607 / 27 | element 4, asphere |
| 9 | -48.8062 | 0.518976 | air | asphere |
| 10 | 2.022648 | 0.602701 | 1.531 / 56 | element 5, asphere |
| 11 | 1.223396 | 0.542734 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.167336 |  |
| 13 | infinity | 0.726281 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.167336 |  |
| 15 | infinity | 0.048205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.79007 | -3.2E-04 | -6.93E-03 | -8.09E-05 | -1.67E-03 |
| 3 | 1.014251 | -1.208E-02 | -5.79E-03 | -2.2E-04 | -2.7E-04 |
| 4 | -428.018 | -1.579E-02 | 4.587E-03 | -9.8E-04 | 8.55E-04 |
| 5 | -0.07654 | -6.87E-03 | 5.291E-03 | 1.016E-03 | -1.9E-04 |
| 6 | -1.02436 | 3.291E-03 | 4.976E-03 | 2.467E-03 | -9.62E-05 |
| 7 | -1.05811 | 3.1569E-02 | -2.48E-03 | 8.12E-04 | 3.43E-04 |
| 8 | -839.609 | 6.125E-03 | -5.24E-03 | 1.87E-04 | -3.59E-05 |
| 9 | 404.1097 | -3.2E-04 | -2.58E-03 | -4.13E-05 | 4E-05 |
| 10 | -19.4234 | -3.519E-02 | 9.2E-04 | 2.91E-04 | -1.59E-05 |
| 11 | -6.13598 | -2.203E-02 | 1.276E-03 | -3.48E-05 | -2.4E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.63 | mm | 0.0225 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
