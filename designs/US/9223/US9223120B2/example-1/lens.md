# Telephoto lens, 12 elements, 1 mm, f/2.67

- lens: US9223120B2/example-1
- source: US9223120B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.67
- half_field_deg: 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 1 mm at f/2.67, with a half field
of 5.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.298939 | 0.03506 | 1.51633 / 64.14 | element 1 |
| 2 | -0.862653 | 0.03974 | air |  |
| 3 | 0.935377 | 0.04748 | 1.497 / 81.54 | element 2 |
| 4 | -0.827006 | 0.01015 | air |  |
| 5 | -0.722893 | 0.01143 | 1.77284 / 49.84 | element 3 |
| 6 | 2.530705 | 0.00057 | air |  |
| 7 | 0.38448 | 0.04612 | 1.497 / 81.54 | element 4 |
| 8 | 3.829815 | 0.08686 | air |  |
| 9 | -0.752628 | 0.03224 | 1.48008 / 68.39 | element 5 |
| 10 | 0.37998 | 0.08316 | 1.497 / 81.54 | element 6 |
| 11 | -0.67604 | 0.01651 | air |  |
| 12 | 8.467449 | 0.00847 | 1.47999 / 58.75 | element 7 |
| 13 | 0.260695 | 0.05972 | air |  |
| 14 | infinity | 0.11459 | air | stop |
| 15 | 0.381278 | 0.02742 | 1.43875 / 94.93 | element 8 |
| 16 | -8.05665 | 0.03842 | air |  |
| 17 | -2.674288 | 0.04362 | 1.83001 / 32.02 | element 9 |
| 18 | -0.524911 | 0.04523 | air |  |
| 19 | -0.35376 | 0.02768 | 1.53416 / 48.59 | element 10 |
| 20 | 0.212736 | 0.0958 | air |  |
| 21 | 0.478661 | 0.0601 | 1.71979 / 55 | element 11 |
| 22 | -0.196185 | 0.02653 | 1.55259 / 45.14 | element 12 |
| 23 | -104.47808 | 0.05714 | air |  |
| 24 | infinity | 0.01314 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.17906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
