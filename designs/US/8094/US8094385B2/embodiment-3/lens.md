# Camera lens, 10 elements, 51.53 mm, f/1.44

- lens: US8094385B2/embodiment-3
- source: US8094385B2
- example: Embodiment 3, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.53
- f_number: 1.44
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Image pickup lens and image pickup apparatus". It
has 10 elements with spherical surfaces only. The focal length is 51.53 mm at f/1.44, with a half
field of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.182 | 2 | 1.69895 / 30.05 | element 1 |
| 2 | 53.861 | 7.5 | air |  |
| 3 | 70.104 | 8.902 | 1.83481 / 42.72 | element 2 |
| 4 | -90.662 | 10.855 | air |  |
| 5 | 42.149 | 5.189 | 1.90366 / 31.32 | element 3 |
| 6 | 104.829 | 0.2 | air |  |
| 7 | 28.679 | 4 | 1.90366 / 31.32 | element 4 |
| 8 | 34.73 | 1.717 | air |  |
| 9 | 47.625 | 1.9 | 1.69895 / 30.05 | element 5 |
| 10 | 20.508 | 7.736 | air |  |
| 11 | infinity | 6.364 | air | stop |
| 12 | -27.699 | 1.8 | 1.75211 / 25.05 | element 6 |
| 13 | 84.671 | 10 | 1.618 / 63.4 | element 7 |
| 14 | -21.121 | 2 | 1.84666 / 23.78 | element 8 |
| 15 | -33.695 | 0.2 | air |  |
| 16 | -192.166 | 5.536 | 1.90366 / 31.32 | element 9 |
| 17 | -57.259 | 0.2 | air |  |
| 18 | 141.342 | 3.783 | 1.90366 / 31.32 | element 10 |
| 19 | -247.927 | 32.6 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | 3.063179 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.53 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
