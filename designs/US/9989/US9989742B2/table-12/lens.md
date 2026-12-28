# Zoom lens, 12 elements, 7.2 to 13.61 mm, f/3.51 to 4.55

- lens: US9989742B2/table-12
- source: US9989742B2
- example: Table 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.61
- f_number: 3.51 to 4.55
- half_field_deg: 48.55 to 30.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging device, and method for
manufacturing the optical system". It has 12 elements and 3 aspheric surfaces. The focal length is
7.2 to 13.61 mm at f/3.51 to 4.55, with a half field of 48.55 to 30.02 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d9 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.51 | 48.555 | 3.753 | 15.689 | 8.795 | 2.177976 |
| 2 | 9.3 | 3.84 | 40.495 | 7.823 | 9.189 | 11.225 | 2.178499 |
| 3 | 13.61 | 4.55 | 30.02 | 10.234 | 1.6 | 16.403 | 2.178175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.9692 | 6.5093 | 1.5168 / 63.88 | element 1 |
| 2 | 70.1229 | d2 | air |  |
| 3 | 32.9319 | 1.6 | 1.69412 / 53.35 | element 2 |
| 4 | 9.2229 | 8.51 | air | asphere |
| 5 | -171.82 | 1 | 1.77387 / 47.25 | element 3 |
| 6 | 14.1608 | 4.1 | air | asphere |
| 7 | 70.3709 | 1 | 1.49782 / 82.57 | element 4 |
| 8 | 13.5161 | 3.55 | 1.834 / 37.18 | element 5 |
| 9 | 120.5189 | d9 | air |  |
| 10 | 65.9078 | 1.35 | 1.58144 / 40.98 | element 6 |
| 11 | -47.4499 | 3.924 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 15.9664 | 2 | 1.49782 / 82.57 | element 7 |
| 14 | -11.9898 | 0.8 | 1.744 / 44.8 | element 8 |
| 15 | 49.2044 | 1.33 | air |  |
| 16 | 14.864 | 0.8 | 1.85026 / 32.35 | element 9 |
| 17 | 11.0117 | 3.15 | 1.5168 / 63.88 | element 10 |
| 18 | -19.0727 | 4.44 | air |  |
| 19 | 83.0724 | 4 | 1.49782 / 82.57 | element 11 |
| 20 | -10.8705 | 1 | 1.77387 / 47.25 | element 12 |
| 21 | -58.7999 | d21 | air | asphere |
| 22 | infinity | 2.79 | 1.5168 / 64.11 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.1413 | 2.66088E-04 | -1.52598E-06 | 1.49703E-08 | -7.82E-11 |
| 6 | -5.2267 | 2.82881E-04 | -1.25698E-06 | 1.49915E-08 | -1.65036E-11 |
| 21 | -0.2452 | 1.46866E-04 | 5.96991E-07 | 1.12606E-08 | -7.38845E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.178 | mm | 0.00871 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.555 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 9.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.178 | mm | 0.00871 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.495 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 13.61 | mm | 0.0544 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.178 | mm | 0.00871 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.02 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
