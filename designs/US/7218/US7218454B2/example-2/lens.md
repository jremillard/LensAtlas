# Camera lens, 3 elements, 0.5 mm

- lens: US7218454B2/example-2
- source: US7218454B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5
- f_number: 3.14
- half_field_deg: 59.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Endoscope objective lens". It has 3 elements
with spherical surfaces only. The focal length is 0.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3399 | 1.55919 / 53.9 | element 1 |
| 2 | 0.607 | 0.4067 | air |  |
| 3 | infinity | 0.0486 | air | stop |
| 4 | -1.3658 | 0.6313 | 1.816 / 46.7 | element 2 |
| 5 | -0.607 | 0.2428 | air |  |
| 6 | 1.2407 | 1.5827 | 1.713 / 53.9 | element 3 |
| 7 | infinity | -0.023994 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.086 | mm | 0.00869 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.975 | mm | 0.0078 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
