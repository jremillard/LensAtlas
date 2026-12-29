# Zoom lens, 16 elements, 8.901 to 8.687 mm

- lens: US9939609B2/table-1
- source: US9939609B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.901 to 8.687
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens system,
interchangeable lens device, and camera system". It has 16 elements with spherical surfaces only.
The focal length is 8.901 to 8.687 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 21 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.42.
- Field: image heights up to 10.81.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | d9 | d26 |
|---|---|---|---|
| 1 | 8.9012 | 25 | 72.766672 |
| 2 | 8.7928 | 15 | 72.774308 |
| 3 | 8.687 | 5 | 72.78196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.897 | 3.05 | 2.00272 / 19.3 | element 1 |
| 2 | -20.47 | 0.7 | air |  |
| 3 | 197.928 | 2.59 | 1.78472 / 25.7 | element 2 |
| 4 | 61.303 | 5.7 | 1.497 / 81.6 | element 3 |
| 5 | -28.017 | 0.7 | air |  |
| 6 | 86.348 | 3.61 | 1.437 / 95.1 | element 4 |
| 7 | -79.022 | 0.9 | 1.7552 / 27.5 | element 5 |
| 8 | 38.024 | 5.57 | 1.437 / 95.1 | element 6 |
| 9 | -42.534 | d9 | air |  |
| 10 | 55.313 | 0.9 | 1.6968 / 55.5 | element 7, stop |
| 11 | 26.336 | 6.73 | 1.437 / 95.1 | element 8 |
| 12 | -36.939 | 5.363 | air |  |
| 13 | -35.216 | 0.9 | 1.8061 / 33.3 | element 9 |
| 14 | -67.691 | 2.847 | air |  |
| 15 | -130.282 | 0.9 | 1.5927 / 35.4 | element 10 |
| 16 | 22.294 | 4.15 | 2.00069 / 25.5 | element 11 |
| 17 | 84.223 | 3.74 | air |  |
| 18 | -32.682 | 0.9 | 1.6727 / 32.2 | element 12 |
| 19 | 501.532 | 1.51 | air |  |
| 20 | 46.793 | 5.78 | 1.497 / 81.6 | element 13 |
| 21 | -25.632 | 0.9 | 2.00069 / 25.5 | element 14 |
| 22 | -37.853 | 26.709 | air |  |
| 23 | 31.817 | 3.38 | 1.7552 / 27.5 | element 15 |
| 24 | infinity | 21.832 | air |  |
| 25 | -12.065 | 0.9 | 1.8042 / 46.5 | element 16 |
| 26 | 188.983 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9012 | mm | 0.0356 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 72.77962 | mm | 0.291 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.7928 | mm | 0.0352 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.78726 | mm | 0.291 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 8.687 | mm | 0.0347 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.79491 | mm | 0.291 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated -16.4788), `bf_2` (calculated -15.4785), `bf_3` (calculated
  -14.5023): printed BF is the image distance for an object 21 mm before surface 1, not for
  infinity.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this numerical aperture. It is on the side of
  the object: the lens magnifies about 10 to 20 times.
