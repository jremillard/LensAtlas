# Camera lens, 6 elements, 5.72 mm, f/2

- lens: US7924510B2/example-8
- source: US7924510B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 2
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 6 elements with spherical surfaces only. The focal length is 5.72 mm
at f/2, with a half field of 27.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.1898 | 0.64929 | 1.7725 / 49.6 | element 1 |
| 2 | 6.0042 | 2.83898 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 49.2587 | 2.27253 | 1.801 / 35 | element 2 |
| 5 | -10.7722 | 0.16364 | air |  |
| 6 | 7.6889 | 4.99743 | 1.755 / 52.3 | element 3 |
| 7 | -11.0276 | 0.84258 | air |  |
| 8 | -7.3298 | 0.72074 | 1.92286 / 18.9 | element 4 |
| 9 | 7.5457 | 0.78085 | air |  |
| 10 | -18.4074 | 1.95853 | 1.83481 / 42.7 | element 5 |
| 11 | -7.1618 | 0.10516 | air |  |
| 12 | 9.4599 | 2.45008 | 1.788 / 47.4 | element 6 |
| 13 | -29.1004 | 5.312076 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.31 | mm | 0.0212 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.3 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
