# Telephoto lens, 15 elements, 123.279 mm, f/2.89

- lens: US10620398B2/example-5
- source: US10620398B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 123.279
- f_number: 2.89
- half_field_deg: 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 15 elements with spherical
surfaces only. The focal length is 123.279 mm at f/2.89, with a half field of 6.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.12593 | 3.153 | 1.48749 / 70.24 | element 1 |
| 2 | -1054.24176 | 0.312 | air |  |
| 3 | 356.37465 | 3.886 | 1.43875 / 94.66 | element 2 |
| 4 | -323.08873 | 0.408 | air |  |
| 5 | 118.15055 | 4.135 | 1.43875 / 94.66 | element 3 |
| 6 | 382.03666 | 0.5 | air |  |
| 7 | 68.69085 | 6.928 | 1.673 / 38.15 | element 4 |
| 8 | -209.01258 | 2.311 | 1.804 / 46.58 | element 5 |
| 9 | 151.61639 | 4.942 | air |  |
| 10 | 790.87527 | 1.799 | 1.51742 / 52.43 | element 6 |
| 11 | 44.29003 | 55.3 | air |  |
| 12 | 47.79939 | 4.016 | 1.43875 / 94.66 | element 7 |
| 13 | -269.20482 | 0.1 | air |  |
| 14 | 38.6128 | 1.21 | 1.76182 / 26.52 | element 8 |
| 15 | 23.45793 | 5.014 | 1.497 / 81.54 | element 9 |
| 16 | 1219.13484 | 4.1 | air |  |
| 17 | infinity | 1.7 | air | stop |
| 18 | 482.95618 | 1 | 1.85442 / 25.28 | element 10 |
| 19 | 33.902 | 1.257 | air |  |
| 20 | 82.80932 | 2.365 | 1.883 / 40.76 | element 11 |
| 21 | -169.24757 | 3 | air |  |
| 22 | -268.78374 | 1.11 | 1.673 / 38.15 | element 12 |
| 23 | 16.11218 | 2.8 | 2.001 / 29.13 | element 13 |
| 24 | 21.88858 | 3.5 | air |  |
| 25 | -73.20078 | 1.52 | 1.62041 / 60.29 | element 14 |
| 26 | -614.77438 | 6.039 | air |  |
| 27 | 57.16994 | 4.21 | 1.85553 / 23.52 | element 15 |
| 28 | -82.25431 | 38.529 | air |  |
| 29 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.279 | mm | 0.493 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
