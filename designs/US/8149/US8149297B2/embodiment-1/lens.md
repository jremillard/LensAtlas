# Zoom lens, 12 elements, 4.301 to 47.438 mm, f/3.28 to 5.09

- lens: US8149297B2/embodiment-1
- source: US8149297B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.301 to 47.438
- f_number: 3.28 to 5.09
- half_field_deg: 42.81 to 4.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zooms lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.301 to 47.438 mm at f/3.28 to
5.09, with a half field of 42.81 to 4.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3007 | 3.27846 | 42.8104 | 0.305 | 15.218 | 4.1289 | 3.7055 | 0.875403 |
| 2 | 13.8388 | 4.28177 | 14.624 | 8.7502 | 4.9127 | 3.9787 | 8.5621 | 0.869128 |
| 3 | 47.4383 | 5.08881 | 4.2606 | 18.1095 | 1.24 | 12.8898 | 2.8635 | 0.865877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.995 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.061 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.061 | 2.847 | 1.497 / 81.6 | element 3 |
| 4 | 106.498 | 0.15 | air |  |
| 5 | 19.937 | 2.179 | 1.72916 / 54.7 | element 4 |
| 6 | 66.383 | d6 | air |  |
| 7 | 46.758 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.204 | 2.92 | air |  |
| 9 | -27.856 | 0.4 | 1.7859 / 43.9 | element 6 |
| 10 | 12.367 | 0.475 | air |  |
| 11 | 10.232 | 1.341 | 1.94595 / 18 | element 7 |
| 12 | 48.882 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.297 | 1.767 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 8.402 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 50.506 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 50.506 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.31 | d19 | air |  |
| 20 | 11.714 | 1.578 | 1.51788 / 70.1 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | -0.228822 | -1.79052E-03 | -2.03953E-04 | 6.65739E-05 | -2.75026E-05 | 5.38981E-06 | -5.53822E-07 | 2.31265E-08 |
| 20 | 0 | -7.84816E-04 | 6.11566E-05 | -8.70671E-06 | 2.07853E-07 | 1.30642E-08 | -4.9535E-10 | 9.73908E-14 |
| 21 | 0 | -9.08686E-04 | 7.9905E-05 | -1.33973E-05 | 7.26054E-07 | -1.80771E-08 | 3.95939E-10 | -6.83275E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3007 | mm | 0.0172 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87558 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.8104 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.8388 | mm | 0.0554 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86948 | mm | 0.00692 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.624 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 47.4383 | mm | 0.19 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86672 | mm | 0.0237 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2606 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
