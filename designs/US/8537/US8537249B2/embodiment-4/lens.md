# Zoom lens, 14 elements, 41.2 to 169.75 mm, f/4.12 to 5.77

- lens: US8537249B2/embodiment-4
- source: US8537249B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.2 to 169.75
- f_number: 4.12 to 5.77
- half_field_deg: 15.07 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 41.2
to 169.75 mm at f/4.12 to 5.77, with a half field of 15.07 to 3.57 degrees. The table gives 3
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
| 1 | 41.2001 | 4.12045 | 15.0729 | 1.2796 | 29.1073 | 2.6029 | 22.7865 | 1.5 | 15.050375 |
| 2 | 83.6369 | 4.9446 | 7.2771 | 16.2394 | 14.1475 | 6.5552 | 16.2852 | 4.049 | 15.049989 |
| 3 | 169.75 | 5.76841 | 3.5688 | 29.2429 | 1.144 | 2.5686 | 15.6044 | 8.7164 | 15.047189 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.4491 | 4.1649 | 1.48749 / 70.4 | element 1 |
| 2 | -406.3817 | 0.15 | air |  |
| 3 | 38.2011 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 25.1895 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 129.0381 | d5 | air |  |
| 6 | 3113.9546 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.0945 | 2.7565 | 1.94595 / 18 | element 5 |
| 8 | 25.7173 | 1.8289 | air |  |
| 9 | -42.7327 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 86.2371 | d10 | air |  |
| 11 | 17.8562 | 4.4736 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -555.9357 | 1.5 | air | asphere |
| 13 | infinity | 1.8095 | air | stop |
| 14 | 47.1043 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 12.3033 | 3.2584 | 1.48749 / 70.4 | element 9 |
| 16 | 33.0188 | 1.6 | air |  |
| 17 | 21.1658 | 4.772 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -20.484 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -32.122 | d19 | air |  |
| 20 | 41.5305 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 15.9407 | d21 | air |  |
| 22 | -25.7566 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 155.4282 | d23 | air |  |
| 24 | 48.685 | 3.8586 | 1.84666 / 23.8 | element 14 |
| 25 | -62.8994 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.42197E-05 | -3.87023E-08 | -7.25139E-10 | -1.69659E-11 |
| 12 | 0 | 5.33503E-06 | 5.614E-08 | -3.64586E-09 | 3.30029E-12 |
| 17 | 0 | -2.5457E-05 | 1.62685E-07 | -6.47257E-09 | 6.23772E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2001 | mm | 0.165 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.05 | mm | 0.0602 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.0729 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 83.6369 | mm | 0.335 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.05 | mm | 0.0602 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 169.75 | mm | 0.679 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.05 | mm | 0.0849 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
