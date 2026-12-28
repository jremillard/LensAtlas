# Zoom lens, 16 elements, 46.35 to 169.75 mm, f/4.12 to 5.77

- lens: US8837055B2/embodiment-6
- source: US8837055B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.35 to 169.75
- f_number: 4.12 to 5.77
- half_field_deg: 13.39 to 3.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 46.35
to 169.75 mm at f/4.12 to 5.77, with a half field of 13.39 to 3.63 degrees. The table gives 3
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
| 1 | 46.3504 | 4.12045 | 13.3944 | 1 | 5.3255 | 29.2862 | 8.2271 | 8.3374 | 16.957905 |
| 2 | 88.6905 | 5.25336 | 6.8398 | 16.9489 | 5.0984 | 13.5643 | 9.5065 | 7.058 | 16.957044 |
| 3 | 169.75 | 5.76849 | 3.634 | 31.2394 | 3.3722 | 1 | 3.1 | 13.4646 | 16.954983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.9538 | 1 | 1.80518 / 25.5 | element 1 |
| 2 | 42.5747 | 4.9931 | 1.497 / 81.6 | element 2 |
| 3 | -396.4551 | 0.15 | air |  |
| 4 | 57.1057 | 3.3683 | 1.48749 / 70.4 | element 3 |
| 5 | -1612.5577 | d5 | air |  |
| 6 | 674.999 | 0.9 | 1.8061 / 33.3 | element 4 |
| 7 | 15.5678 | 2.1945 | 1.94595 / 18 | element 5 |
| 8 | 29.6247 | d8 | air |  |
| 9 | -33.3082 | 0.7 | 1.62041 / 60.3 | element 6 |
| 10 | 257.3856 | d10 | air |  |
| 11 | 18.9262 | 4.0769 | 1.7143 / 38.9 | element 7, asphere |
| 12 | -303.0649 | 1.5 | air | asphere |
| 13 | infinity | 1.5701 | air | stop |
| 14 | 101.7772 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 13.425 | 3.857 | 1.497 / 81.6 | element 9 |
| 16 | 200.2069 | 6.4327 | air |  |
| 17 | 23.0012 | 3.8789 | 1.5067 / 70.5 | element 10, asphere |
| 18 | -25.704 | 0.8 | 1.80518 / 25.5 | element 11 |
| 19 | -33.8308 | d19 | air |  |
| 20 | 21.2256 | 0.6 | 1.83481 / 42.7 | element 12 |
| 21 | 12.9142 | 3.8795 | air |  |
| 22 | -38.3393 | 0.6 | 1.7725 / 49.6 | element 13 |
| 23 | 18.917 | 3.0076 | 1.76182 / 26.6 | element 14 |
| 24 | -51.1154 | 0.15 | air |  |
| 25 | 48.9473 | 0.8154 | 1.7725 / 49.6 | element 15 |
| 26 | 18.6416 | d26 | air |  |
| 27 | 17.4728 | 3.1594 | 1.5168 / 64.2 | element 16 |
| 28 | 29.439 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -1.02115E-05 | -1.05302E-08 |
| 12 | 0 | 3.20166E-06 | 1.24871E-08 |
| 17 | 0 | -2.23016E-05 | 2.24085E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3504 | mm | 0.185 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.96 | mm | 0.0678 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.3944 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 88.6905 | mm | 0.355 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.96 | mm | 0.0678 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8398 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 169.75 | mm | 0.679 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.96 | mm | 0.0849 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.634 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
