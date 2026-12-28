# Zoom lens, 16 elements, 46.35 to 164.901 mm, f/4.12 to 5.77

- lens: US8837055B2/embodiment-5
- source: US8837055B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.35 to 164.901
- f_number: 4.12 to 5.77
- half_field_deg: 13.41 to 3.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 46.35
to 164.901 mm at f/4.12 to 5.77, with a half field of 13.41 to 3.75 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d19 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46.3498 | 4.12014 | 13.4141 | 1.0941 | 5.6914 | 28.3599 | 8.2829 | 8.8123 | 17.183464 |
| 2 | 82.4153 | 5.25371 | 7.3813 | 15.5107 | 5.0619 | 14.5728 | 9.54 | 7.5551 | 17.183303 |
| 3 | 164.9012 | 5.76824 | 3.7466 | 30.7886 | 3.3569 | 1 | 3.2591 | 13.8361 | 17.181809 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.4018 | 1 | 1.80518 / 25.5 | element 1 |
| 2 | 41.5547 | 4.7975 | 1.497 / 81.6 | element 2 |
| 3 | -436.5364 | 0.15 | air |  |
| 4 | 58.6127 | 3.2172 | 1.48749 / 70.4 | element 3 |
| 5 | -1454.7217 | d5 | air |  |
| 6 | 495.5653 | 0.9 | 1.8061 / 33.3 | element 4 |
| 7 | 15.5557 | 2.195 | 1.94595 / 18 | element 5 |
| 8 | 29.3582 | d8 | air |  |
| 9 | -32.597 | 0.7 | 1.62041 / 60.3 | element 6 |
| 10 | 290.3313 | d10 | air |  |
| 11 | 18.9509 | 4.0169 | 1.7143 / 38.9 | element 7, asphere |
| 12 | -255.3369 | 1.5115 | air | asphere |
| 13 | infinity | 1.5634 | air | stop |
| 14 | 103.6272 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 13.3317 | 3.8112 | 1.497 / 81.6 | element 9 |
| 16 | 222.1471 | 7.3927 | air |  |
| 17 | 23.2338 | 3.8576 | 1.5067 / 70.5 | element 10, asphere |
| 18 | -25.6301 | 0.8 | 1.80518 / 25.5 | element 11 |
| 19 | -34.0425 | d19 | air |  |
| 20 | 20.3288 | 0.6 | 1.83481 / 42.7 | element 12 |
| 21 | 13.0927 | 3.133 | air |  |
| 22 | -32.1614 | 0.6 | 1.7725 / 49.6 | element 13 |
| 23 | 22.8062 | 2.9762 | 1.76182 / 26.6 | element 14 |
| 24 | -38.1149 | 0.15 | air |  |
| 25 | 51.2937 | 0.7394 | 1.7725 / 49.6 | element 15 |
| 26 | 17.8849 | d26 | air |  |
| 27 | 17.4429 | 3.2312 | 1.5168 / 64.2 | element 16 |
| 28 | 29.6546 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -9.71527E-06 | -7.84804E-09 |
| 12 | 0 | 3.99238E-06 | 1.21228E-08 |
| 17 | 0 | -2.08789E-05 | -3.79883E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3498 | mm | 0.185 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.18 | mm | 0.0687 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4141 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 82.4153 | mm | 0.33 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.18 | mm | 0.0687 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.3813 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 164.9012 | mm | 0.66 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.18 | mm | 0.0825 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.7466 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
