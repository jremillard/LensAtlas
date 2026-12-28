# Telephoto lens, 14 elements, 101.836 mm, f/1.45

- lens: US12222478B2/example-1
- source: US12222478B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 101.836
- f_number: 1.45
- half_field_deg: 11.93
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system". It has 14 elements with spherical surfaces only. The focal
length is 101.836 mm at f/1.45, with a half field of 11.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.929 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.2322 | 5.196 | 1.59349 / 67 | element 1 |
| 2 | 2286.1815 | 0.1 | air |  |
| 3 | 106.1131 | 8.799 | 1.49782 / 82.57 | element 2 |
| 4 | -590.5812 | 0.1 | air |  |
| 5 | 69.8793 | 12.053 | 1.49782 / 82.57 | element 3 |
| 6 | -214.2463 | 3.5 | 1.72047 / 34.71 | element 4 |
| 7 | 180.9613 | 7.73 | air |  |
| 8 | -154.4937 | 4 | 1.6594 / 26.87 | element 5 |
| 9 | -81.0152 | 2.5 | 1.48749 / 70.32 | element 6 |
| 10 | 47.8415 | 16.973 | air |  |
| 11 | 60.7242 | 7.163 | 2.001 / 29.13 | element 7 |
| 12 | -460.3383 | 0.1 | air |  |
| 13 | 208.4116 | 7.434 | 1.6524 / 55.27 | element 8 |
| 14 | -53.4087 | 1.8 | 1.69895 / 30.13 | element 9 |
| 15 | 29.0458 | 5.561 | air |  |
| 16 | infinity | 1.6 | air | stop |
| 17 | 147.6794 | 6.054 | 1.59319 / 67.9 | element 10 |
| 18 | -46.4486 | 0.1 | air |  |
| 19 | -46.8596 | 1.6 | 1.72047 / 34.71 | element 11 |
| 20 | 25.2268 | 8.064 | 1.7725 / 49.62 | element 12 |
| 21 | -295.7416 | 2.754 | air |  |
| 22 | -48.0556 | 1.8 | 1.58144 / 40.98 | element 13 |
| 23 | 109.5213 | 5.418 | 2.001 / 29.13 | element 14 |
| 24 | -58.1271 | 40.419886 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 101.836 | mm | 0.407 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 40.419 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.929 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
