# Wide-angle lens, 2 elements, 0.42 mm, f/2.97

- lens: US11966011B2/embodiment-1
- source: US11966011B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.42
- f_number: 2.97
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 2 elements and 4 aspheric surfaces. The focal length is 0.42 mm at f/2.97, with a
half field of 50.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.7596 | 0.8956 | 1.54 / 56.1 | element 1, asphere |
| 2 | -1.8631 | 0.4342 | air | asphere |
| 3 | infinity | -0.0085 | air | stop in the patent, stop |
| 4 | 0.5477 | 0.2272 | 1.64 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | -0.965 | 0.3651 | air | 4 in the patent, asphere |
| 6 | infinity | 0.21 | 1.52 / 64.2 | 5 in the patent |
| 7 | infinity | 0.0682 | air | 6 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5108 | 7.4497E-01 | -1.299E+00 | 1.562E+00 | -1.1998E+00 | 5.4915E-01 | -1.1617E-01 | 0 |
| 2 | 5.5467 | 4.4004E+00 | -3.2641E+00 | 6.0072E+01 | -1.0272E+03 | 1.2218E+04 | -2.0684E+04 | 0 |
| 4 | -3.6869 | 2.0273E+00 | 2.9497E+02 | -4.6285E+03 | -1.8928E+05 | -7.9391E+05 | 9.6812E+06 | -4.9938E+07 |
| 5 | -22.2296 | 4.1399E+00 | 6.7409E+01 | -3.8585E+03 | 1.2885E+05 | -3.7817E+05 | 8.4012E+06 | -6.4516E+08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -1.9225E+10 | -1.1208E+09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.42 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.58 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  object distance.
