# Zoom lens, 13 elements, 4.645 to 60.998 mm, f/3.24 to 5.89

- lens: US9285573B2/embodiment-4
- source: US9285573B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.645 to 60.998
- f_number: 3.24 to 5.89
- half_field_deg: 42.39 to 3.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 13 elements and 7 aspheric surfaces. The focal length is
4.645 to 60.998 mm at f/3.24 to 5.89, with a half field of 42.39 to 3.59 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6449 | 3.24252 | 42.3856 | 0.6275 | 18.6962 | 3.9936 | 2.9427 | 0.776174 |
| 2 | 16.7994 | 4.33845 | 12.85 | 10.4291 | 6.6413 | 7.0403 | 6.7 | 0.743792 |
| 3 | 60.9984 | 5.88945 | 3.593 | 17.5772 | 0.3 | 16.8915 | 3.0528 | 0.746207 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.5313 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 20.6056 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 20.6056 | 3.696 | 1.497 / 81.6 | element 3 |
| 4 | 495.9526 | 0.15 | air |  |
| 5 | 23.5765 | 2.5619 | 1.8042 / 46.5 | element 4 |
| 6 | 118.9821 | d6 | air |  |
| 7 | -31.3617 | 0.3 | 1.8047 / 41 | element 5, asphere |
| 8 | 5.8908 | 3.3908 | air | asphere |
| 9 | -12.8021 | 0.4 | 1.772 / 50 | element 6, asphere |
| 10 | 325.8828 | 0.15 | air |  |
| 11 | 19.1347 | 1.1443 | 1.94595 / 18 | element 7 |
| 12 | -70.463 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 5.7266 | 3.4248 | 1.51845 / 70 | element 8, asphere |
| 15 | -31.2649 | 1.371 | air | asphere |
| 16 | 8.9437 | 2.0587 | 1.744 / 44.7 | element 9 |
| 17 | -6.2326 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -6.2326 | 0.3 | 1.90366 / 31.3 | element 11 |
| 19 | 5.566 | 1.0931 | air |  |
| 20 | 11.2432 | 1.1527 | 1.497 / 81.6 | element 12 |
| 21 | 65.754 | d21 | air |  |
| 22 | 14.7406 | 1.594 | 1.772 / 50 | element 13, asphere |
| 23 | 93.1178 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -8.58774E-05 | 4.93898E-05 | -1.93244E-06 | 3.10404E-08 | -1.96085E-10 | 0 |
| 8 | 0 | -6.3234E-04 | 3.47251E-05 | 3.55755E-06 | -3.27972E-07 | 2.35443E-08 | -6.48041E-10 |
| 9 | 0 | -1.52455E-04 | -1.19476E-06 | -6.60745E-07 | 1.6532E-07 | -7.45618E-09 | 1.09719E-10 |
| 14 | 0 | -1.66766E-04 | 9.35994E-05 | -3.19597E-05 | 5.97E-06 | -4.56658E-07 | 9.85421E-09 |
| 15 | 0 | 7.92875E-04 | 4.44402E-05 | -3.65432E-06 | 2.43466E-07 | 2.14983E-07 | -2.39062E-08 |
| 22 | 0 | -5.26996E-05 | 1.71711E-05 | -5.23359E-07 | 5.54034E-09 | 0 | 0 |
| 23 | 0 | -2.22035E-05 | 1.08471E-05 | -2.27154E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6449 | mm | 0.0186 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.77607 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3856 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 16.7994 | mm | 0.0672 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.74365 | mm | 0.0084 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.85 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 60.9984 | mm | 0.244 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.74673 | mm | 0.0305 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.593 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (no ray gets through): calculation failure, not a table error; no ray
  through the stop centre traces on the proper side at 42.39 deg and 4.52 comes from a spurious ray
  (opposite image side); prescription and aspheres match the print.
