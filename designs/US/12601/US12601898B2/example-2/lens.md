# Telephoto lens, 14 elements, 145.65 mm, f/6.49

- lens: US12601898B2/example-2
- source: US12601898B2
- example: Example 2, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145.65
- f_number: 6.49
- half_field_deg: 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements with spherical surfaces only. The focal length is 145.65 mm at f/6.49, with a half
field of 10.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.1777 | 1.9202 | 1.91082 / 35.25 | element 1 |
| 2 | 133.4793 | 0.1 | air |  |
| 3 | 21.3758 | 4.497 | 1.497 / 81.54 | element 2 |
| 4 | 277.0688 | 1.495 | air |  |
| 5 | -58.9789 | 1.4996 | 1.816 / 46.55 | element 3 |
| 6 | 107.5133 | 2.7786 | 1.56732 / 42.82 | element 4 |
| 7 | -45.3891 | 0.2471 | air |  |
| 8 | 40.7613 | 1.5916 | 1.91082 / 35.25 | element 5 |
| 9 | 13.5126 | 3.534 | 1.497 / 81.54 | element 6 |
| 10 | 99.6724 | 1.4999 | air |  |
| 11 | infinity | 1.5002 | air | stop |
| 12 | 27.5796 | 5.0088 | 1.58144 / 40.75 | element 7 |
| 13 | 58.1176 | 1.0001 | 1.816 / 46.55 | element 8 |
| 14 | 20.3966 | 10.4823 | air |  |
| 15 | -60.9164 | 2.1212 | 1.85026 / 32.3 | element 9 |
| 16 | -10.5918 | 1.5102 | 1.816 / 46.55 | element 10 |
| 17 | 27.5619 | 1.7036 | air |  |
| 18 | 26.0103 | 4.3893 | 1.58144 / 40.91 | element 11 |
| 19 | -16.5982 | 1.5003 | 1.72916 / 54.67 | element 12 |
| 20 | 69.632 | 5.709 | air |  |
| 21 | 48.3476 | 6.2074 | 1.62589 / 35.71 | element 13 |
| 22 | -35.3985 | 4.5714 | air |  |
| 23 | -24.7743 | 1.4004 | 1.94595 / 17.98 | element 14 |
| 24 | -45.5303 | 30.0388 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.65 | mm | 0.583 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.4 deg | 27.35 | mm | 0.547 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
