# Zoom lens, 16 elements, 51.25 to 243.75 mm, f/4.6 to 6.4

- lens: US11150451B2/example-10
- source: US11150451B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.25 to 243.75
- f_number: 4.6 to 6.4
- half_field_deg: 16.2 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements with spherical surfaces only. The
focal length is 51.25 to 243.75 mm at f/4.6 to 6.4, with a half field of 16.2 to 3.4 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.25 | 4.6 | 16.2 | 1.5 | 33.847 | 20.245 | 7.944 | 14.315952 |
| 2 | 150 | 5.44 | 5.5 | 42.947 | 12.518 | 9.019 | 19.17 | 30.455233 |
| 3 | 243.75 | 6.4 | 3.4 | 53.964 | 1.5 | 2 | 26.189 | 45.812061 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.12588 | 2 | 1.6727 / 32.2 | element 1 |
| 2 | 54.8666 | 4.428 | 1.5168 / 63.9 | element 2 |
| 3 | 312.17775 | 0 | air |  |
| 4 | 101.16252 | 3.952 | 1.58913 / 61.2 | element 3 |
| 5 | -323.20365 | d5 | air |  |
| 6 | 43.38347 | 3.058 | 1.84666 / 23.8 | element 4 |
| 7 | -138.79221 | 0.687 | air |  |
| 8 | -376.50943 | 1 | 1.8061 / 41 | element 5 |
| 9 | 28.98442 | 2.791 | air |  |
| 10 | -34.24602 | 1 | 1.8061 / 41 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 91.93396 | 4.597 | 1.618 / 63.3 | element 7 |
| 14 | -20.7069 | 1 | 1.85026 / 32.4 | element 8 |
| 15 | -85.24875 | 0 | air |  |
| 16 | 26.52497 | 2.766 | 1.83481 / 42.7 | element 9 |
| 17 | 53.58887 | 9.298 | air |  |
| 18 | 1031.0232 | 1 | 1.83481 / 42.7 | element 10 |
| 19 | 19.27465 | 4.338 | 1.49782 / 82.6 | element 11 |
| 20 | -49.99316 | 0 | air |  |
| 21 | 71.99304 | 2.412 | 1.79504 / 28.7 | element 12 |
| 22 | -115.55384 | d22 | air |  |
| 23 | 169183.09 | 2.296 | 1.72825 / 28.4 | element 13 |
| 24 | -37.98446 | 0.527 | air |  |
| 25 | -42.61955 | 1 | 1.83481 / 42.7 | element 14 |
| 26 | 61.50123 | d26 | air |  |
| 27 | -19.99185 | 1 | 1.83481 / 42.7 | element 15 |
| 28 | -44.54325 | 0 | air |  |
| 29 | 106.57684 | 2.315 | 1.84666 / 23.8 | element 16 |
| 30 | -279.81339 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.25 | mm | 0.205 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.319 | mm | 0.0573 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.2 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.464 | mm | 0.122 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.5 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 243.75 | mm | 0.975 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.827 | mm | 0.183 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
