# Zoom lens, 13 elements, 30 to 107.089 mm, f/4.16 to 5.68

- lens: US7889439B2/table-17
- source: US7889439B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 107.089
- f_number: 4.16 to 5.68
- half_field_deg: 15.97 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with zoom lens
system, and method of manufacturing zoom lens system". It has 13 elements with spherical surfaces
only. The focal length is 30 to 107.089 mm at f/4.16 to 5.68, with a half field of 15.97 to 4.39
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 29.9999 | 4.16 | 15.97 | 2 | 10.216 | 17.9247 | 0.487116 |
| 2 | 66.4434 | 4.89 | 7.025 | 21.653 | 5.1472 | 24.0759 | 0.484199 |
| 3 | 107.0887 | 5.68 | 4.395 | 27.9021 | 1.5 | 30.738 | 0.480698 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 273.7117 | 0.95 | 1.834 / 37.16 | element 1 |
| 2 | 55.6806 | 3 | 1.49782 / 82.52 | element 2 |
| 3 | -68.2296 | 4.57 | air |  |
| 4 | 40.7804 | 2.21 | 1.49782 / 82.52 | element 3 |
| 5 | 389.8809 | d5 | air |  |
| 6 | -37.6582 | 1.92 | 1.84666 / 23.78 | element 4 |
| 7 | -13.8724 | 0.8 | 1.56384 / 60.66 | element 5 |
| 8 | 24.1738 | 1.69 | air |  |
| 9 | -13.0806 | 0.8 | 1.62041 / 60.29 | element 6 |
| 10 | -322.7438 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 48.0311 | 2.08 | 1.497 / 81.54 | element 7 |
| 13 | -33.861 | 0.1 | air |  |
| 14 | 26.7689 | 3.28 | 1.603 / 65.44 | element 8 |
| 15 | -12.8497 | 0.8 | 1.80384 / 33.89 | element 9 |
| 16 | 339.1966 | 0.1 | air |  |
| 17 | 14.2282 | 2.7 | 1.618 / 63.33 | element 10 |
| 18 | -74.4328 | 6.7 | air |  |
| 19 | -60.3246 | 0.8 | 1.83481 / 42.71 | element 11 |
| 20 | 6.9024 | 3.5 | 1.62004 / 36.26 | element 12 |
| 21 | -15.8495 | 1.2 | air |  |
| 22 | -8.8529 | 1.2 | 1.788 / 47.37 | element 13 |
| 23 | -16.7933 | d23 | air |  |
| 24 | infinity | 1 | 1.5168 / 64.12 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.9999 | mm | 0.12 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4998 | mm | 0.015 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.97 deg, position 1 | 8.5 | mm | 0.17 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 66.4434 | mm | 0.266 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4999 | mm | 0.0332 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.025 deg, position 2 | 8.5 | mm | 0.17 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 107.0887 | mm | 0.428 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4999 | mm | 0.0535 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.395 deg, position 3 | 8.5 | mm | 0.17 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
