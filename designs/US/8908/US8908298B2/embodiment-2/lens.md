# Zoom lens, 14 elements, 15.3 to 44.1 mm, f/2.8 to 3.4

- lens: US8908298B2/embodiment-2
- source: US8908298B2
- example: Numerical Embodiment 2, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 44.1
- f_number: 2.8 to 3.4
- half_field_deg: 19 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and electronic
imaging apparatus using the same". It has 14 elements with spherical surfaces only. The focal length
is 15.3 to 44.1 mm at f/2.8 to 3.4, with a half field of 19 to 6.3 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.3 | 2.8 | 19 | 3.4 | 3.919 | 6.112 | 12.97 | 0.529541 |
| 2 | 26 | 3.2 | 10.9 | 19.692 | 2.729 | 2.484 | 14.754 | 0.529245 |
| 3 | 44.1 | 3.4 | 6.3 | 33.068 | 1.25 | 0.6 | 15.215 | 0.529391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.552 | 1 | 1.834 / 37.3 | element 1 |
| 2 | 51.255 | 4.465 | 1.497 / 81.6 | element 2 |
| 3 | -78.678 | 1.682 | air |  |
| 4 | 35.854 | 3.48 | 1.497 / 81.6 | element 3 |
| 5 | 137.718 | d5 | air |  |
| 6 | -73.922 | 0.9 | 1.72916 / 54.7 | element 4 |
| 7 | 32.989 | 0.601 | air |  |
| 8 | -91.589 | 1 | 1.65132 / 57.7 | element 5 |
| 9 | 8.63 | 2.431 | 1.84533 / 29.4 | element 6 |
| 10 | 50.943 | 3.644 | air |  |
| 11 | -18.067 | 0.9 | 1.70025 / 55.4 | element 7 |
| 12 | 39.329 | d12 | air |  |
| 13 | infinity | 1.4 | air | stop |
| 14 | 37.781 | 2.457 | 1.48759 / 70.3 | element 8 |
| 15 | -8.412 | 0.9 | 1.80463 / 45.2 | element 9 |
| 16 | -16.728 | d16 | air |  |
| 17 | 13.683 | 2.714 | 1.772 / 49.7 | element 10 |
| 18 | -303.835 | 0.12 | air |  |
| 19 | 10.757 | 3.008 | 1.497 / 81.6 | element 11 |
| 20 | -43.872 | 1.4 | 1.805 / 34.7 | element 12 |
| 21 | 8.197 | 1.017 | air |  |
| 22 | 27.395 | 2.195 | 1.83391 / 42.1 | element 13 |
| 23 | -20.136 | 1.434 | air |  |
| 24 | -9.233 | 4.371 | 1.847 / 23.8 | element 14 |
| 25 | -14.029 | d25 | air |  |
| 26 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 27 | infinity | 2.02 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.00765 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 19.0 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.9 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 44.1 | mm | 0.176 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0221 | printed | TABLE-US-00018 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.3 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 4.98772), `ih_2` (calculated 5.0185), `ih_3` (calculated
  4.98185): the printed height may be that of the image sensor, or a rounded field angle.
