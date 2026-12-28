# Wide-angle lens, 5 elements, 1.949 mm, f/2.06

- lens: US9939610B2/embodiment-1
- source: US9939610B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.949
- f_number: 2.06
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single
focal length lens system, camera, and automobile". It has 5 elements and 5 aspheric surfaces. The
focal length is 1.949 mm at f/2.06, with a half field of 72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.2702 | 0.8 | 1.5168 / 64.2 | element 1 |
| 2 | 8.122 | 0.83 | air |  |
| 3 | 204.6956 | 0.7 | 1.5336 / 56.2 | element 2, asphere |
| 4 | 1.3171 | 1.1919 | air | asphere |
| 5 | 6.2727 | 2.1389 | 1.71736 / 29.5 | element 3 |
| 6 | -4.7602 | 0.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.1683 | 0.7964 | 1.6345 / 23.9 | element 4, asphere |
| 9 | 0.8416 | 2.6267 | 1.5336 / 56.2 | element 5, asphere |
| 10 | -2.499 | 2.6415 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1000 | -8.26736E-03 | 6.3036E-04 | -2.0038E-05 | 0 | 0 |
| 4 | -0.602742 | -1.11343E-02 | -4.17757E-03 | -4.28238E-04 | 0 | 0 |
| 8 | -4.50671 | -4.38365E-03 | 8.87783E-03 | -6.35719E-03 | 2.30638E-03 | 0 |
| 9 | -0.795705 | -1.17372E-01 | -3.31253E-02 | 6.06183E-02 | -3.32809E-02 | 6.06336E-03 |
| 10 | -4.02485 | -9.61783E-03 | 3.41167E-03 | 3.86418E-04 | -9.72353E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9491 | mm | 0.0078 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.0 deg | 2.2114 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
