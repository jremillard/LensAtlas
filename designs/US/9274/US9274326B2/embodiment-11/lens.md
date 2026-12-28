# Zoom lens, 7 elements, 3.595 to 16.682 mm, f/2.83 to 7.2

- lens: US9274326B2/embodiment-11
- source: US9274326B2
- example: Embodiment 11, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.595 to 16.682
- f_number: 2.83 to 7.2
- half_field_deg: 50.57 to 13.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 7 elements and 10 aspheric surfaces. The focal length is
3.595 to 16.682 mm at f/2.83 to 7.2, with a half field of 50.57 to 13.36 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.5955 | 2.83057 | 50.5735 | 12.298 | 2.3252 | 1.6 | 0.526299 |
| 2 | 7.7081 | 4.11051 | 26.7023 | 3.8976 | 3.2593 | 4.3834 | 0.551432 |
| 3 | 16.6816 | 7.19689 | 13.3603 | 0.5 | 2.3 | 14.5417 | 0.529913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2000 | 0.3 | 1.8047 / 41 | element 1, asphere |
| 2 | 5.2315 | 4.253 | air | asphere |
| 3 | 8.5723 | 2.3694 | 2.102 / 16.8 | element 2, asphere |
| 4 | 9.8971 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 3.5913 | 2.9142 | 1.59282 / 68.6 | element 3 |
| 7 | -10.5495 | 0.4 | 1.92286 / 20.9 | element 4 |
| 8 | -295.4639 | 0.383 | air |  |
| 9 | 3.3774 | 0.6 | 1.52996 / 55.8 | element 5, asphere |
| 10 | 2.751 | d10 | air | asphere |
| 11 | 36.4095 | 0.6 | 1.52996 / 55.8 | element 6, asphere |
| 12 | 9.3616 | d12 | air | asphere |
| 13 | 41.49 | 2.2 | 1.52996 / 55.8 | element 7, asphere |
| 14 | -6.7565 | 0.31 | air | asphere |
| 15 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.5571E-03 | -5.55554E-05 | 8.13001E-07 | -5.16454E-09 | 0 | 0 | 0 |
| 2 | 0 | 9.93804E-04 | 3.22831E-05 | -8.61786E-07 | -1.1059E-07 | 0 | 0 | 0 |
| 3 | 0 | -4.7311E-04 | 6.98924E-05 | -5.72653E-06 | 3.68389E-07 | -1.60896E-08 | 3.88946E-10 | -3.95616E-12 |
| 4 | 0 | -5.05344E-04 | 7.87312E-05 | -6.64803E-06 | 3.20949E-07 | -6.54684E-09 | 0 | 0 |
| 9 | 0 | -1.00356E-02 | -4.23711E-03 | 1.10553E-03 | -5.10811E-04 | 7.74125E-05 | 0 | 0 |
| 10 | 0 | -5.82345E-03 | -2.17327E-03 | -7.89908E-04 | 1.79971E-04 | 0 | 0 | 0 |
| 11 | 0 | -5.2685E-03 | 9.15284E-04 | -4.86427E-05 | -3.75981E-06 | 0 | 0 | 0 |
| 12 | 0 | -4.64467E-03 | 7.46853E-04 | -2.92234E-05 | -3.45687E-06 | 0 | 0 | 0 |
| 13 | 0 | 6.55072E-05 | 5.5636E-05 | -2.07669E-06 | 4.60303E-08 | 0 | 0 | 0 |
| 14 | 0 | 3.18851E-03 | -7.03962E-05 | -3.34723E-07 | 5.98192E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5955 | mm | 0.0144 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.52615 | mm | 0.006 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.5735 deg, position 1 | 3.43 | mm | 0.0686 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 7.7081 | mm | 0.0308 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.55112 | mm | 0.006 | printed | TABLE-US-00031 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.7023 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 16.6816 | mm | 0.0667 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52894 | mm | 0.00834 | printed | TABLE-US-00031 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.3603 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
