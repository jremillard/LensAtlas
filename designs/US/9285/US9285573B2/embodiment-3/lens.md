# Zoom lens, 13 elements, 4.645 to 52.399 mm, f/3.22 to 5.86

- lens: US9285573B2/embodiment-3
- source: US9285573B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.645 to 52.399
- f_number: 3.22 to 5.86
- half_field_deg: 42.6 to 4.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 13 elements and 7 aspheric surfaces. The focal length is
4.645 to 52.399 mm at f/3.22 to 5.86, with a half field of 42.6 to 4.18 degrees. The table gives 3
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
| 1 | 4.645 | 3.22157 | 42.597 | 0.4906 | 17.657 | 3.8367 | 2.6602 | 0.775547 |
| 2 | 15.5999 | 4.34379 | 13.8787 | 8.9958 | 5.6905 | 6.4278 | 6.7 | 0.75194 |
| 3 | 52.3994 | 5.85721 | 4.1805 | 16.5 | 0.3 | 16.0843 | 3 | 0.74303 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.9866 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 19.2921 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.2921 | 2.8835 | 1.497 / 81.6 | element 3 |
| 4 | 186.6254 | 0.15 | air |  |
| 5 | 22.8525 | 2.1265 | 1.8042 / 46.5 | element 4 |
| 6 | 113.6847 | d6 | air |  |
| 7 | -56.7078 | 0.3 | 1.8047 / 41 | element 5, asphere |
| 8 | 5.588 | 3.506 | air | asphere |
| 9 | -11.5319 | 0.4 | 1.772 / 50 | element 6, asphere |
| 10 | -150.2604 | 0.15 | air |  |
| 11 | 22.7244 | 1.0922 | 1.94595 / 18 | element 7 |
| 12 | -50.1729 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 5.47 | 3.4254 | 1.51845 / 70 | element 8, asphere |
| 15 | -27.2505 | 1.1755 | air | asphere |
| 16 | 9.0899 | 1.9699 | 1.744 / 44.7 | element 9 |
| 17 | -6.5325 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -6.5325 | 0.3 | 1.90366 / 31.3 | element 11 |
| 19 | 5.3201 | 1.124 | air |  |
| 20 | 10.0527 | 1.224 | 1.497 / 81.6 | element 12 |
| 21 | 58.5213 | d21 | air |  |
| 22 | 15.0645 | 1.5397 | 1.772 / 50 | element 13, asphere |
| 23 | 89.615 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -1.78054E-04 | 4.87857E-05 | -1.92618E-06 | 3.11771E-08 | -1.98035E-10 | 0 |
| 8 | 0 | -6.15715E-04 | 3.54329E-05 | 3.39574E-06 | -3.24029E-07 | 2.30597E-08 | -6.62002E-10 |
| 9 | 0 | -6.89382E-05 | 4.47455E-06 | -8.951E-07 | 1.67335E-07 | -7.34789E-09 | 1.12687E-10 |
| 14 | 0 | -1.83783E-04 | 8.23332E-05 | -2.90236E-05 | 5.73502E-06 | -4.54757E-07 | 9.77076E-09 |
| 15 | 0 | 9.56808E-04 | 4.66025E-05 | -2.44285E-06 | 2.23228E-07 | 2.13081E-07 | -2.40496E-08 |
| 22 | 0 | -6.6675E-05 | 1.44621E-05 | -6.43388E-07 | 5.48989E-09 | 0 | 0 |
| 23 | 0 | -2.27364E-05 | 6.22248E-06 | -3.33711E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.645 | mm | 0.0186 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.77545 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.597 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 15.5999 | mm | 0.0624 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.75181 | mm | 0.0078 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.8787 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 52.3994 | mm | 0.21 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.74337 | mm | 0.0262 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.1805 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
