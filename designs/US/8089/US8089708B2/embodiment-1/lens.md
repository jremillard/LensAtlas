# Camera lens, 8 elements, 18.4 mm, f/1.41

- lens: US8089708B2/embodiment-1
- source: US8089708B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 1.41
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system, optical device with lens system,
and method of manufacturing lens system". It has 8 elements with spherical surfaces only. The focal
length is 18.4 mm at f/1.41, with a half field of 25.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.195 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.5187 | 1 | 1.6398 / 34.47 | element 1 |
| 2 | 15.4491 | 5.3679 | air |  |
| 3 | 19.0803 | 4.172 | 1.816 / 46.62 | element 2 |
| 4 | -97.5071 | 0.681 | air |  |
| 5 | 12.5873 | 2.9537 | 1.883 / 40.76 | element 3 |
| 6 | 25.8743 | 1.3636 | 1.58144 / 40.75 | element 4 |
| 7 | 8.424 | 4.1109 | air |  |
| 8 | infinity | 3.8528 | air | stop |
| 9 | -8.4657 | 0.8 | 1.84666 / 23.78 | element 5 |
| 10 | 29.538 | 3.9532 | 1.6968 / 55.53 | element 6 |
| 11 | -12.2593 | 0.2 | air |  |
| 12 | -5668.6643 | 2.871 | 1.883 / 40.76 | element 7 |
| 13 | -25.4387 | 0.2 | air |  |
| 14 | 30.3775 | 3.0034 | 1.883 / 40.76 | element 8 |
| 15 | -352.0344 | 7.5 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.1 |  |
| 17 | infinity | 1.5 | air |  |
| 18 | infinity | 1.87 | 1.5168 / 64.1 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.195 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
