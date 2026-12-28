# Telephoto lens, 17 elements, 392 mm, f/2.88

- lens: US11686926B2/example-1
- source: US11686926B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 2.88
- half_field_deg: 3.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
of manufacturing optical system". It has 17 elements with spherical surfaces only. The focal length
is 392 mm at f/2.88, with a half field of 3.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.1225 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1200.3702 | 5 | 1.5168 / 63.88 | element 1 |
| 2 | 1199.7895 | 1 | air |  |
| 3 | 250.7159 | 16.414 | 1.43385 / 95.25 | element 2 |
| 4 | -766.9715 | 45 | air |  |
| 5 | 158.9944 | 18.72 | 1.43385 / 95.25 | element 3 |
| 6 | -400 | 2.261 | air |  |
| 7 | -377.2918 | 6 | 1.61266 / 44.46 | element 4 |
| 8 | 461.797 | 95.451 | air |  |
| 9 | 70.0576 | 4 | 1.795 / 45.31 | element 5 |
| 10 | 47.5719 | 11.944 | 1.49782 / 82.57 | element 6 |
| 11 | 1223.8482 | 13.847 | air |  |
| 12 | -546.4128 | 2.5 | 1.8061 / 40.97 | element 7 |
| 13 | 76.7318 | 6.996 | air |  |
| 14 | -241.8168 | 4.5 | 1.6594 / 26.87 | element 8 |
| 15 | -56.6228 | 2.5 | 1.48749 / 70.32 | element 9 |
| 16 | 234.8099 | 33.495 | air |  |
| 17 | infinity | 5.1 | air | stop |
| 18 | 95.5702 | 6 | 1.755 / 52.33 | element 10 |
| 19 | -75.3662 | 1.8 | 1.80809 / 22.74 | element 11 |
| 20 | -757.8081 | 4.5 | air |  |
| 21 | 279.8087 | 4.7 | 1.74971 / 24.66 | element 12 |
| 22 | -82.7607 | 1.8 | 1.59319 / 67.9 | element 13 |
| 23 | 50.0447 | 3.39 | air |  |
| 24 | -226.0744 | 1.8 | 1.83481 / 42.73 | element 14 |
| 25 | 105.6328 | 4.25 | air |  |
| 26 | infinity | 0.25 | air |  |
| 27 | 105.0729 | 3.7 | 1.6968 / 55.52 | element 15 |
| 28 | -158.4684 | 0.1 | air |  |
| 29 | 92.2518 | 4 | 1.72047 / 34.71 | element 16 |
| 30 | -129.1724 | 1.8 | 1.92119 / 23.96 | element 17 |
| 31 | 404.5216 | 7.5 | air |  |
| 32 | infinity | 1.5 | 1.5168 / 63.88 |  |
| 33 | infinity | 74.503211 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 74.502 | mm | 0.298 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.1225 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
