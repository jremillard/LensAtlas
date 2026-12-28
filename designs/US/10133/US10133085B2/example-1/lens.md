# Zoom lens, 17 elements, 12.283 to 98.501 mm, f/4.08

- lens: US10133085B2/example-1
- source: US10133085B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.283 to 98.501
- f_number: 4.08
- half_field_deg: 41.6 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens with blur correction and image pickup
apparatus using the same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.283 to
98.501 mm at f/4.08, with a half field of 41.6 to 6.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.283 | 4.08 | 41.6 | 0.6 | 42.474 | 1.984 | 2.963 | 16.324373 |
| 2 | 34.65 | 4.08 | 16.85 | 15.147 | 9.145 | 14.012 | 9.511 | 16.325914 |
| 3 | 98.501 | 4.078 | 6.05 | 69.59 | 1.094 | 19.446 | 20.57 | 16.331057 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.91 | 2.25 | 1.85478 / 24.8 | element 1 |
| 2 | 84.831 | 6.888 | 1.497 / 81.54 | element 2 |
| 3 | 1062.746 | 0.15 | air |  |
| 4 | 81.135 | 4.788 | 1.497 / 81.54 | element 3 |
| 5 | 191.519 | d5 | air |  |
| 6 | 459.062 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 17.961 | 7.677 | air | asphere |
| 8 | -29.044 | 1 | 1.70154 / 41.24 | element 5 |
| 9 | 26.622 | 6.689 | 2.00069 / 25.46 | element 6 |
| 10 | -36.383 | 1.886 | air |  |
| 11 | -21.481 | 1 | 1.883 / 40.76 | element 7 |
| 12 | -55.189 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 26.975 | 3.79 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -2309.789 | 5.234 | air | asphere |
| 16 | -424.469 | 3.909 | 1.497 / 81.54 | element 9 |
| 17 | -27.528 | 0.2 | air |  |
| 18 | 57.112 | 1 | 1.74077 / 27.79 | element 10 |
| 19 | 18.222 | 7.206 | 1.497 / 81.54 | element 11 |
| 20 | -41.721 | d20 | air |  |
| 21 | 189.338 | 0.9 | 1.8061 / 40.92 | element 12, asphere |
| 22 | 13.844 | 2.196 | 1.8081 / 22.76 | element 13 |
| 23 | 22.154 | d23 | air |  |
| 24 | 52.938 | 4.732 | 1.497 / 81.54 | element 14 |
| 25 | -37.941 | 2.395 | air |  |
| 26 | 338.438 | 0.9 | 1.8061 / 40.92 | element 15, asphere |
| 27 | 20.646 | 1.96 | 1.8081 / 22.76 | element 16 |
| 28 | 24.756 | 1.595 | air |  |
| 29 | 27.418 | 5.491 | 1.48749 / 70.23 | element 17 |
| 30 | -65.872 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.7729E-06 | 8.2311E-08 | -4.01E-10 | 6.4707E-13 |
| 7 | 0 | -9.0338E-06 | 4.851E-08 | 4.9964E-10 | -4.67E-12 |
| 14 | 0 | 5.8905E-06 | 1.3995E-08 | -1.551E-11 | 0 |
| 15 | 0 | 3.944E-05 | 2.4403E-08 | -6.7933E-11 | 0 |
| 21 | 0 | -2.0409E-06 | 7.5819E-10 | 2.9761E-11 | 0 |
| 26 | 0 | -1.8749E-06 | 6.5424E-09 | -7.2311E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.283 | mm | 0.0491 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.324 | mm | 0.0653 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 9.77 | mm | 0.195 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 34.65 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.324 | mm | 0.0653 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 98.501 | mm | 0.394 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.324 | mm | 0.0653 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
