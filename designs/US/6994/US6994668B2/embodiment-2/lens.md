# Wide-angle lens, 6 elements, 1.217 mm

- lens: US6994668B2/embodiment-2
- source: US6994668B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.217
- f_number: 6.66
- half_field_deg: 67.14
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Four-group endoscope objective lens". It
has 6 elements with spherical surfaces only. The focal length is 1.217 mm, with a half field of
67.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.145 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88299 / 44.4 | element 1 |
| 2 | 0.844 | 0.35 | air |  |
| 3 | 10 | 0.368 | 1.80609 / 40.9 | element 2 |
| 4 | 1.174 | 1.234 | 1.84665 / 23.8 | element 3 |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.035 | air | stop |
| 7 | 10 | 0.934 | 1.62041 / 60.3 | element 4 |
| 8 | -1.775 | 0.1 | air |  |
| 9 | 8.273 | 1 | 1.62041 / 60.3 | element 5 |
| 10 | -1 | 0.4 | 1.84665 / 23.8 | element 6 |
| 11 | -2.04 | 0.45 | air |  |
| 12 | infinity | 0.83 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.035 | air |  |
| 14 | infinity | 2.8 | 1.55919 / 53.9 |  |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | -0.000754 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.217 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 67.145 deg | 1.201 | mm | 0.024 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Aperture: the plots of the patent are labelled with this F-number.
