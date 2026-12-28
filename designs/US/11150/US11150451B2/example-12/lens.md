# Zoom lens, 14 elements, 51.25 to 243.75 mm, f/4.6 to 6.4

- lens: US11150451B2/example-12
- source: US11150451B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.25 to 243.75
- f_number: 4.6 to 6.4
- half_field_deg: 16.3 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 14 elements with spherical surfaces only. The
focal length is 51.25 to 243.75 mm at f/4.6 to 6.4, with a half field of 16.3 to 3.4 degrees. The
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.25 | 4.6 | 16.3 | 2.1 | 33.17 | 4.527 | 19.874 | 14.639697 |
| 2 | 150 | 5.75 | 5.5 | 38.221 | 7.458 | 11.69 | 12.712 | 35.312728 |
| 3 | 243.75 | 6.4 | 3.4 | 52.544 | 2.118 | 22.401 | 2 | 50.252624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.21439 | 3.473 | 1.58913 / 61.2 | element 1 |
| 2 | -1179.1406 | 0.1 | air |  |
| 3 | 222.26301 | 2 | 1.6727 / 32.2 | element 2 |
| 4 | 60.36065 | 4.687 | 1.5168 / 63.9 | element 3 |
| 5 | -909.25899 | d5 | air |  |
| 6 | 53.20676 | 3.338 | 1.84666 / 23.8 | element 4 |
| 7 | -102.10478 | 0.1 | air |  |
| 8 | -204.74251 | 1 | 1.835 / 43 | element 5 |
| 9 | 38.40297 | 2.777 | air |  |
| 10 | -37.01261 | 1 | 1.835 / 43 | element 6 |
| 11 | 2769.9227 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 81.3932 | 3.21 | 1.58913 / 61.2 | element 7 |
| 14 | -59.40915 | 0.2 | air |  |
| 15 | 27.88318 | 5.036 | 1.497 / 81.7 | element 8 |
| 16 | -33.99594 | 1 | 1.834 / 37.2 | element 9 |
| 17 | 77.23226 | 15.525 | air |  |
| 18 | -48.29093 | 2.187 | 1.7552 / 27.6 | element 10 |
| 19 | -29.43837 | d19 | air |  |
| 20 | 40.77306 | 3.352 | 1.497 / 81.7 | element 11 |
| 21 | -31.47364 | 1 | 1.835 / 43 | element 12 |
| 22 | -93.41414 | d22 | air |  |
| 23 | -26.11628 | 3.423 | 1.84666 / 23.8 | element 13 |
| 24 | -15.43819 | 1 | 1.835 / 43 | element 14 |
| 25 | 1918.4248 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.25 | mm | 0.205 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.639 | mm | 0.0586 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.3 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.312 | mm | 0.141 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 243.75 | mm | 0.975 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.247 | mm | 0.201 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
