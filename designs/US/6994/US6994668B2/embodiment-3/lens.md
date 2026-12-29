# Wide-angle lens, 6 elements, 1.735 mm

- lens: US6994668B2/embodiment-3
- source: US6994668B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.735
- f_number: 7.17
- half_field_deg: 67.04
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Four-group endoscope objective lens". It
has 6 elements with spherical surfaces only. The focal length is 1.735 mm, with a half field of
67.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.04 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.576 | 1.88299 / 44.4 | element 1 |
| 2 | 0.986 | 0.368 | air |  |
| 3 | 8.054 | 1.146 | 1.84665 / 23.8 | element 2 |
| 4 | -2.22 | 0.5 | 1.80609 / 40.9 | element 3 |
| 5 | -1789.16 | 0 | air |  |
| 6 | infinity | 0.05 | air | stop |
| 7 | 9.896 | 1.072 | 1.62041 / 60.3 | element 4 |
| 8 | -1.666 | 0.123 | air |  |
| 9 | 15.968 | 1.202 | 1.62041 / 60.3 | element 5 |
| 10 | -1.25 | 0.5 | 1.84665 / 23.8 | element 6 |
| 11 | -3.197 | 0.738 | air |  |
| 12 | infinity | 0.81 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.035 | air |  |
| 14 | infinity | 3.7 | 1.55919 / 53.9 |  |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.000916 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.735 | mm | 0.00694 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.617 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 67.04 deg | 1.7496 | mm | 0.035 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Aperture: the plots of the patent are labelled with this F-number.
