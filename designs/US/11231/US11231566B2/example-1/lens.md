# Zoom lens, 14 elements, 24.72 to 67.9 mm, f/4

- lens: US11231566B2/example-1
- source: US11231566B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 43.4 to 17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 5
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 43.4 to 17
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 43.4 | 2 | 21.355 | 1.63 | 9.084 | 6.556 | 13.711 | 0.1 |
| 2 | 46.3 | 4.25 | 24.3 | 16.335 | 7.927 | 1.662 | 9.053 | 1.978 | 30.988 | 0.099 |
| 3 | 67.9 | 4 | 17 | 29.807 | 2.222 | 1.111 | 9.604 | 1 | 38.797 | 0.099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.56269 | 2.09 | 1.84666 / 23.8 | element 1 |
| 2 | 40.07848 | 8.659 | 1.755 / 52.3 | element 2 |
| 3 | 165.87769 | d3 | air |  |
| 4 | 305.23816 | 2 | 1.83357 / 41.5 | element 3, asphere |
| 5 | 15.91291 | 8.769 | air | asphere |
| 6 | -46.53317 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 47.28615 | 0.15 | air |  |
| 8 | 36.78652 | 3.869 | 2.0006 / 25.5 | element 5 |
| 9 | -4410.9555 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 25.5 | 5.056 | 1.61881 / 63.9 | element 6, asphere |
| 12 | -55.83871 | 1.974 | air |  |
| 13 | -29.70567 | 2.979 | 1.755 / 52.3 | element 7 |
| 14 | -17.48858 | 1.5 | 1.91435 / 31 | element 8 |
| 15 | -26.37061 | 0.15 | air |  |
| 16 | 30.89509 | 1.5 | 1.95375 / 32.3 | element 9 |
| 17 | 13.37829 | 4.608 | 1.59848 / 57.2 | element 10 |
| 18 | -117.59347 | d18 | air |  |
| 19 | 297.46406 | 1.5 | 1.55332 / 71.7 | element 11 |
| 20 | 20.5363 | d20 | air | asphere |
| 21 | 143.35194 | 6.018 | 1.55332 / 71.7 | element 12 |
| 22 | -24.59285 | d22 | air | asphere |
| 23 | -42.73323 | 4.479 | 1.84666 / 23.8 | element 13 |
| 24 | -25.30641 | 0.331 | air |  |
| 25 | -31.61248 | 1.5 | 1.85026 / 32.4 | element 14 |
| 26 | 200 | d26 | air |  |
| 27 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.25659E-06 | -1.91556E-08 | 2.52781E-11 | -1.35238E-14 |
| 5 | -1 | 2.80706E-05 | 6.07832E-08 | -2.35463E-11 | 1.70671E-13 |
| 11 | 0 | -1.67018E-05 | -1.56513E-09 | 3.10565E-12 | -5.19087E-13 |
| 20 | 0 | 4.64472E-06 | -7.82369E-08 | 6.72266E-10 | -6.64718E-12 |
| 22 | 0 | 1.52142E-05 | -5.80147E-09 | -8.01313E-12 | 3.2401E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 15.31 | mm | 0.0612 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.4 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 46.3 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 32.587 | mm | 0.13 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 40.396 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
