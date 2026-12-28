# Zoom lens, 14 elements, 46.35 to 169.751 mm, f/4.12 to 5.77

- lens: US8537249B2/embodiment-3
- source: US8537249B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.35 to 169.751
- f_number: 4.12 to 5.77
- half_field_deg: 13.29 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 46.35
to 169.751 mm at f/4.12 to 5.77, with a half field of 13.29 to 3.57 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46.3505 | 4.12045 | 13.2929 | 1.3551 | 26.7842 | 2.5948 | 24.275 | 1.5 | 15.050836 |
| 2 | 88.7109 | 4.94457 | 6.8441 | 14.9506 | 13.1887 | 6.2149 | 17.7696 | 4.3854 | 15.049893 |
| 3 | 169.7507 | 5.76851 | 3.5698 | 27.1014 | 1.0379 | 2.6 | 16.9871 | 8.7829 | 15.047671 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.4481 | 4.1406 | 1.48749 / 70.4 | element 1 |
| 2 | -293.6756 | 0.15 | air |  |
| 3 | 36.9793 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 24.7697 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 117.903 | d5 | air |  |
| 6 | 300.8667 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.1521 | 2.5251 | 1.94595 / 18 | element 5 |
| 8 | 24.7545 | 1.7806 | air |  |
| 9 | -39.9809 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 95.9897 | d10 | air |  |
| 11 | 18.1384 | 4.9773 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -250.0483 | 1.6999 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 52.45 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 12.4801 | 3.6599 | 1.48749 / 70.4 | element 9 |
| 16 | 40.028 | 1.6 | air |  |
| 17 | 22.231 | 4.8647 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -21.709 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -34.2442 | d19 | air |  |
| 20 | 41.3947 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 15.8677 | d21 | air |  |
| 22 | -27.2003 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 95.2405 | d23 | air |  |
| 24 | 51.1272 | 4.0415 | 1.84666 / 23.8 | element 14 |
| 25 | -54.8913 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.55541E-05 | -2.89455E-08 | -4.68397E-10 | -1.14625E-11 |
| 12 | 0 | 4.26859E-06 | 5.46129E-08 | -2.61559E-09 | 2.0113E-12 |
| 17 | 0 | -2.19082E-05 | 1.18133E-07 | -4.30068E-09 | 3.85076E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3505 | mm | 0.185 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.05 | mm | 0.0602 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.2929 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 88.7109 | mm | 0.355 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.05 | mm | 0.0602 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 169.7507 | mm | 0.679 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.05 | mm | 0.0849 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
