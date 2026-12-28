# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8873145B2/embodiment-5
- source: US8873145B2
- example: Embodiment 5, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.61 to 14.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 11 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.61 to 14.72 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4899 | 3.64002 | 40.6139 | 17.8887 | 1.9261 | 5.1462 | 14.198321 |
| 2 | 24.2337 | 5.30463 | 24.2095 | 6.8686 | 8.0386 | 5.087 | 14.198019 |
| 3 | 40.5299 | 5.82412 | 14.7196 | 0.6 | 17.2687 | 7.0923 | 14.197404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 818.9053 | 0.8 | 1.772 / 50 | element 1, asphere |
| 2 | 9.6631 | 3.7564 | air | asphere |
| 3 | 15.4941 | 1.7456 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 23.3204 | d4 | air | asphere |
| 5 | 11.0109 | 2.3266 | 1.69385 / 53.1 | element 3, asphere |
| 6 | -47.5674 | 1.3984 | air | asphere |
| 7 | infinity | 2 | air | stop |
| 8 | 80.4909 | 0.4 | 1.85026 / 32.3 | element 4 |
| 9 | 6.8064 | 2.7199 | 1.497 / 81.6 | element 5 |
| 10 | -14.4315 | 0.5 | air |  |
| 11 | -48.4115 | 1.1844 | 1.81 / 41 | element 6, asphere |
| 12 | -20.5737 | 0.3 | 1.48749 / 70.4 | element 7 |
| 13 | 51.3925 | d13 | air |  |
| 14 | 1000 | 0.6 | 1.772 / 50 | element 8, asphere |
| 15 | 15.6359 | d15 | air | asphere |
| 16 | 37.0368 | 3.6776 | 1.854 / 40.4 | element 9, asphere |
| 17 | -52.9767 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.67636E-05 | -1.08769E-06 | 2.059E-09 | 5.71092E-12 |
| 2 | 0 | -6.58461E-05 | 1.43615E-06 | -2.43227E-08 | -1.20454E-10 |
| 3 | 0 | -2.73906E-04 | 1.42565E-06 | 0 | 0 |
| 4 | 0 | -2.5894E-04 | 1.03193E-06 | 0 | 0 |
| 5 | 0 | -6.0554E-05 | -6.2321E-08 | 0 | 0 |
| 6 | 0 | 7.90848E-05 | -3.33848E-07 | 1.47948E-08 | -2.49206E-10 |
| 11 | 0 | -1.28991E-05 | -7.72324E-07 | 1.14531E-07 | -3.33837E-09 |
| 14 | 0 | -1.67436E-04 | -2.0564E-07 | 0 | 0 |
| 15 | 0 | -1.6379E-04 | -1.30293E-07 | 0 | 0 |
| 16 | 0 | -2.70902E-05 | 2.6575E-07 | -1.47941E-09 | 4.34252E-12 |
| 17 | 0 | -3.61225E-05 | 1.64099E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4899 | mm | 0.058 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.19899 | mm | 0.0568 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6139 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 24.2337 | mm | 0.0969 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.19907 | mm | 0.0568 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 40.5299 | mm | 0.162 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.19926 | mm | 0.0568 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
