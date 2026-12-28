# Telephoto lens, 12 elements, 100 mm, f/1.9

- lens: US9423592B2/example-4
- source: US9423592B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with a half field
of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.1746 | 9.42 | 1.58913 / 61.14 | element 1 |
| 2 | -457.7296 | 1.09 | air |  |
| 3 | 50.8196 | 9.15 | 1.497 / 81.54 | element 2 |
| 4 | -155.1633 | 2.23 | 1.72916 / 54.68 | element 3 |
| 5 | 96.4373 | 2.25 | air |  |
| 6 | 287.2067 | 2.24 | 1.51742 / 52.15 | element 4 |
| 7 | 24.2107 | 8.42 | 1.497 / 81.54 | element 5 |
| 8 | 122.6312 | 0.07 | air |  |
| 9 | 30.9571 | 2.23 | 1.51742 / 52.15 | element 6 |
| 10 | 22.3594 | 7.48 | air |  |
| 11 | infinity | 5.89 | air | stop |
| 12 | -44.1057 | 2.24 | 1.48749 / 70.45 | element 7 |
| 13 | 18.6887 | 8.99 | 1.497 / 81.54 | element 8 |
| 14 | -66.0952 | 0.07 | air |  |
| 15 | 71.8082 | 10.47 | 1.58913 / 61.14 | element 9 |
| 16 | -105.322 | 2.97 | air |  |
| 17 | 33.8537 | 3.71 | 1.92286 / 20.88 | element 10 |
| 18 | 20.4058 | 4.47 | air |  |
| 19 | -43.7766 | 1.48 | 1.43875 / 94.93 | element 11 |
| 20 | 35.5191 | 3.37 | air |  |
| 21 | 35.512 | 4.1 | 1.8044 / 39.59 | element 12 |
| 22 | -105.6842 | 21.13 | air |  |
| 23 | infinity | 1.71 | 1.51633 / 64.14 |  |
| 24 | infinity | 3.67 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 25.93 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
