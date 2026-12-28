# Camera lens, 14 elements, 46.351 mm, f/4.12

- lens: US8537249B2/embodiment-9
- source: US8537249B2
- example: Embodiment 9, TABLE-US-00033 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.351
- f_number: 4.12
- half_field_deg: 13.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 46.351
mm at f/4.12, with a half field of 13.41 degrees.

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
- Half field: 13.4054 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.7582 | 4.0102 | 1.48749 / 70.4 | element 1 |
| 2 | -356.4749 | 0.15 | air |  |
| 3 | 51.686 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 35.0641 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 164.3304 | 1.1384 | air |  |
| 6 | -1539.9253 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 12.4226 | 2.104 | 1.94595 / 18 | element 5 |
| 8 | 24.2351 | 1.4039 | air |  |
| 9 | -29.7929 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 5547.2637 | 12.9709 | air |  |
| 11 | 16.9718 | 3.9388 | 1.73077 / 40.5 | element 7, asphere |
| 12 | 200.1884 | 1.5716 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 30.8063 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 11.4236 | 3.9466 | 1.48749 / 70.4 | element 9 |
| 16 | 42.0974 | 1.6 | air |  |
| 17 | 20.9896 | 5 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -20.1299 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -30.6907 | 3.5497 | air |  |
| 20 | 36.9111 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 17.4622 | 21.3847 | air |  |
| 22 | -21.1009 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 157.4096 | 1.5 | air |  |
| 24 | 49.2276 | 3.6799 | 1.84666 / 23.8 | element 14 |
| 25 | -59.9495 | 15.050846 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.43371E-05 | -5.28356E-08 | -1.80635E-09 | -1.88606E-11 |
| 12 | 0 | -3.44912E-06 | 4.36943E-08 | -4.32791E-09 | -6.52259E-13 |
| 17 | 0 | -3.15749E-05 | 1.11709E-07 | -2.33213E-09 | 2.11566E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.3507 | mm | 0.185 | printed | TABLE-US-00033 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.05 | mm | 0.0602 | printed | TABLE-US-00033 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.4054 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
