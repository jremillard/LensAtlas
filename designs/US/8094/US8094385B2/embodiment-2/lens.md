# Camera lens, 10 elements, 51.54 mm, f/1.44

- lens: US8094385B2/embodiment-2
- source: US8094385B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.54
- f_number: 1.44
- half_field_deg: 23.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Image pickup lens and image pickup apparatus". It
has 10 elements with spherical surfaces only. The focal length is 51.54 mm at f/1.44, with a half
field of 23.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.3 | 2 | 1.69895 / 30.05 | element 1 |
| 2 | 53.615 | 7.63 | air |  |
| 3 | 70.647 | 8.921 | 1.83481 / 42.72 | element 2 |
| 4 | -89.098 | 10.905 | air |  |
| 5 | 44.445 | 5.043 | 1.90366 / 31.32 | element 3 |
| 6 | 113.586 | 0.2 | air |  |
| 7 | 29.801 | 4.099 | 1.90366 / 31.32 | element 4 |
| 8 | 37.681 | 2.064 | air |  |
| 9 | 54.331 | 1.9 | 1.69895 / 30.05 | element 5 |
| 10 | 21.62 | 7.444 | air |  |
| 11 | infinity | 6.369 | air | stop |
| 12 | -27.739 | 1.8 | 1.84666 / 23.78 | element 6 |
| 13 | 75.595 | 8.706 | 1.618 / 63.4 | element 7 |
| 14 | -35.249 | 0.2 | air |  |
| 15 | -176.945 | 2 | 1.84666 / 23.78 | element 8 |
| 16 | 66.57 | 6 | 1.90366 / 31.32 | element 9 |
| 17 | -62.619 | 0.2 | air |  |
| 18 | 154.78 | 4.404 | 1.90366 / 31.32 | element 10 |
| 19 | -145.378 | 32.6 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | 3.065887 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.54 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
