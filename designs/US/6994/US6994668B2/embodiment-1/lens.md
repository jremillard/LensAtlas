# Wide-angle lens, 6 elements, 1.216 mm

- lens: US6994668B2/embodiment-1
- source: US6994668B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.216
- f_number: 6.72
- half_field_deg: 66.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Four-group endoscope objective lens". It
has 6 elements with spherical surfaces only. The focal length is 1.216 mm, with a half field of 66.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.9 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88299 / 44.4 | element 1 |
| 2 | 0.85 | 0.35 | air |  |
| 3 | 10 | 1.234 | 1.84665 / 23.8 | element 2 |
| 4 | -1.071 | 0.4 | 1.80609 / 40.9 | element 3 |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.035 | air | stop |
| 7 | 10 | 0.97 | 1.62041 / 60.3 | element 4 |
| 8 | -1.8 | 0.1 | air |  |
| 9 | 9.458 | 1 | 1.62041 / 60.3 | element 5 |
| 10 | -1 | 0.4 | 1.84665 / 23.8 | element 6 |
| 11 | -2.053 | 0.458 | air |  |
| 12 | infinity | 0.83 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.035 | air |  |
| 14 | infinity | 2.8 | 1.55919 / 53.9 |  |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.002849 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.216 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.939 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 66.9 deg | 1.201 | mm | 0.024 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Aperture: the plots of the patent are labelled with this F-number.
