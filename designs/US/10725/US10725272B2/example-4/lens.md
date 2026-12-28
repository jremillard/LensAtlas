# Zoom lens, 14 elements, 71.4 to 292 mm, f/4.7 to 6.48

- lens: US10725272B2/example-4
- source: US10725272B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 292
- f_number: 4.7 to 6.48
- half_field_deg: 11.39 to 2.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, imaging apparatus and method for manufacturing variable magnification optical system". It
has 14 elements with spherical surfaces only. The focal length is 71.4 to 292 mm at f/4.7 to 6.48,
with a half field of 11.39 to 2.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.7 | 11.39 | 3 | 32.425 | 11.493 | 39.117242 |
| 2 | 100 | 4.69 | 8.02 | 26.086 | 27.561 | 14.07 | 38.517936 |
| 3 | 292 | 6.48 | 2.74 | 53.441 | 2 | 16.477 | 66.115176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.4475 | 5.443 | 1.5168 / 63.88 | element 1 |
| 2 | -981.169 | 0.2 | air |  |
| 3 | 146.3378 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 41.2453 | 8 | 1.5168 / 63.88 | element 3 |
| 5 | 1154.1773 | d5 | air |  |
| 6 | -105.1301 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 20.4832 | 4.124 | 1.80518 / 25.45 | element 5 |
| 8 | 77.3629 | 1.964 | air |  |
| 9 | -62.6354 | 1 | 1.834 / 37.18 | element 6 |
| 10 | 142.2611 | d10 | air |  |
| 11 | 123.7504 | 3.431 | 1.58913 / 61.22 | element 7 |
| 12 | -57.1062 | d12 | air |  |
| 13 | 33.813 | 5.634 | 1.497 / 81.73 | element 8 |
| 14 | -38.7693 | 1 | 1.80518 / 25.45 | element 9 |
| 15 | -194.5892 | 1.688 | air |  |
| 16 | infinity | 21 | air | stop |
| 17 | -99.8095 | 3.775 | 1.66755 / 41.87 | element 10 |
| 18 | -18.8632 | 1 | 1.58913 / 61.22 | element 11 |
| 19 | 36.8056 | 2.5 | air |  |
| 20 | 34.3226 | 3.724 | 1.5168 / 63.88 | element 12 |
| 21 | -51.2601 | 11.445 | air |  |
| 22 | -20.6818 | 1 | 1.7725 / 49.62 | element 13 |
| 23 | 51.2093 | 3.854 | 1.60342 / 38.03 | element 14 |
| 24 | -30.0976 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.12 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.39 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.52 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.02 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.12 | mm | 0.264 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.74 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
