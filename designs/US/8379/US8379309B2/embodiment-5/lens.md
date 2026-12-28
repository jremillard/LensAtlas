# Zoom lens, 18 elements, 103 to 290.903 mm, f/4.1 to 5.77

- lens: US8379309B2/embodiment-5
- source: US8379309B2
- example: Embodiment 5, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 290.903
- f_number: 4.1 to 5.77
- half_field_deg: 6.02 to 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 18 elements with spherical surfaces only. The focal length is
103 to 290.903 mm at f/4.1 to 5.77, with a half field of 6.02 to 2.09 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d22 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103.0002 | 4.10008 | 6.0244 | 1.6399 | 22.0268 | 13.4234 | 16.6908 | 19.99662 |
| 2 | 173.1132 | 5.20084 | 3.5079 | 52.1654 | 5.8466 | 12.3236 | 10.2861 | 21.192583 |
| 3 | 290.9033 | 5.77077 | 2.0889 | 63.717 | 4.0101 | 11.2572 | 1.349 | 42.759457 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.8926 | 5 | 1.48749 / 70.4 | element 1 |
| 2 | -871.7526 | 0.2 | air |  |
| 3 | 86.1805 | 1.3353 | 1.64769 / 33.8 | element 2 |
| 4 | 47.0693 | 7 | 1.497 / 81.6 | element 3 |
| 5 | 398.9812 | d5 | air |  |
| 6 | 43.8632 | 0.8452 | 1.67003 / 47.2 | element 4 |
| 7 | 33.2284 | 3.2706 | 1.5168 / 64.2 | element 5 |
| 8 | 70.7321 | d8 | air |  |
| 9 | -250.0599 | 0.8018 | 1.7552 / 27.5 | element 6 |
| 10 | 16.7432 | 2.8891 | 1.94595 / 18 | element 7 |
| 11 | 97.2583 | 0.5664 | air |  |
| 12 | -646.1468 | 0.9339 | 1.84666 / 23.9 | element 8 |
| 13 | 36.7248 | d13 | air |  |
| 14 | infinity | 16.8034 | air | stop |
| 15 | 33.2862 | 2.2854 | 1.497 / 81.6 | element 9 |
| 16 | -557.6932 | 0.2 | air |  |
| 17 | infinity | 0.8 | 1.72825 / 28.3 | element 10 |
| 18 | 26.9212 | 4.2684 | air |  |
| 19 | 50.3533 | 2.6776 | 1.5168 / 64.2 | element 11 |
| 20 | -47.9791 | 0.2 | air |  |
| 21 | 25.9135 | 2.5716 | 1.60625 / 63.7 | element 12 |
| 22 | 1577.4508 | d22 | air |  |
| 23 | 152.458 | 0.8 | 1.91082 / 35.2 | element 13 |
| 24 | 22.0431 | 1.453 | air |  |
| 25 | -39.8008 | 2.7309 | 1.75211 / 25 | element 14 |
| 26 | -11.6792 | 0.8 | 1.73351 / 51.2 | element 15 |
| 27 | 79.1885 | 1.7197 | air |  |
| 28 | 29.2333 | 4.8989 | 1.48749 / 70.4 | element 16 |
| 29 | -17.5091 | 2.8032 | air |  |
| 30 | -14.9296 | 0.8 | 1.73351 / 51.2 | element 17 |
| 31 | -27.0717 | 0.2 | air |  |
| 32 | -420.4625 | 1.3366 | 1.84666 / 23.8 | element 18 |
| 33 | -169.6232 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.0002 | mm | 0.412 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.99859 | mm | 0.08 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.0244 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 173.1132 | mm | 0.692 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.19552 | mm | 0.0866 | printed | TABLE-US-00022 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.5079 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 290.9033 | mm | 1.16 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.76568 | mm | 0.171 | printed | TABLE-US-00022 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0889 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
