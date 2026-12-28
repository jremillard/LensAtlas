# Camera lens, 14 elements, 41.2 mm, f/4.12

- lens: US8537249B2/embodiment-12
- source: US8537249B2
- example: Embodiment 12, TABLE-US-00045 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.2
- f_number: 4.12
- half_field_deg: 15.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 41.2
mm at f/4.12, with a half field of 15.18 degrees.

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
- Half field: 15.1834 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.1363 | 4.5747 | 1.48749 / 70.4 | element 1 |
| 2 | -287.823 | 0.15 | air |  |
| 3 | 42.4643 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 29.1741 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 89.6129 | 1.2958 | air |  |
| 6 | -1358.6494 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 12.9241 | 2.2827 | 1.94595 / 18 | element 5 |
| 8 | 26.685 | 1.4468 | air |  |
| 9 | -33.8094 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 144.8514 | 19.3261 | air |  |
| 11 | 17.6399 | 3.9021 | 1.73077 / 40.5 | element 7, asphere |
| 12 | 1055.632 | 1.5001 | air | asphere |
| 13 | infinity | 1.5001 | air | stop |
| 14 | 32.0323 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 11.6011 | 3.1608 | 1.48749 / 70.4 | element 9 |
| 16 | 27.4878 | 1.6 | air |  |
| 17 | 19.6508 | 4.9794 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -18.4676 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -29.1313 | 2.6 | air |  |
| 20 | 41.2887 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 17.0814 | 22.0703 | air |  |
| 22 | -23.6745 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 220.8226 | 1.5 | air |  |
| 24 | 46.8017 | 3.5601 | 1.84666 / 23.8 | element 14 |
| 25 | -70.7377 | 15.049438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.47062E-05 | -1.8289E-07 | -7.93195E-10 | -4.5744E-11 |
| 12 | 0 | -8.641E-06 | -5.26895E-08 | -5.1272E-09 | -8.0474E-12 |
| 17 | 0 | -3.42952E-05 | 1.68516E-07 | -5.58098E-09 | 5.7277E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.1995 | mm | 0.165 | printed | TABLE-US-00045 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.05 | mm | 0.0602 | printed | TABLE-US-00045 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.1834 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
