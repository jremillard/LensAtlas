# Zoom lens, 14 elements, 24.72 to 67.9 mm, f/4

- lens: US11106023B2/example-4
- source: US11106023B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 43.6 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 4
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 43.6 to 16.5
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 43.6 | 1.8 | 23.692 | 5.643 | 8.025 | 12.46 | 0.1 |
| 2 | 46.31 | 4.18 | 23.8 | 17.426 | 7.926 | 9.324 | 4.345 | 24.834 | 0.101 |
| 3 | 67.9 | 4 | 16.5 | 32.352 | 2.285 | 11.669 | 2 | 32.078 | 0.101 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.69882 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 49.37863 | 8.183 | 1.755 / 52.3 | element 2 |
| 3 | 439.48582 | d3 | air |  |
| 4 | 1000 | 2 | 1.7425 / 49.4 | element 3 |
| 5 | 17.13499 | 9.947 | air | asphere |
| 6 | -92.86562 | 1.5 | 1.755 / 52.3 | element 4 |
| 7 | 89.43926 | 1.284 | air |  |
| 8 | 45.22218 | 3.631 | 2.00069 / 25.5 | element 5 |
| 9 | 1279.9305 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 25.91677 | 3.597 | 1.55332 / 71.7 | element 6, asphere |
| 12 | 261.64746 | 0.3 | air |  |
| 13 | 38.95443 | 1 | 1.83481 / 42.7 | element 7 |
| 14 | 23.18065 | 4.122 | 1.618 / 63.3 | element 8 |
| 15 | -155.71305 | 4.035 | air |  |
| 16 | -65.68195 | 1 | 1.83481 / 42.7 | element 9 |
| 17 | 15.75952 | 5.135 | 1.618 / 63.3 | element 10 |
| 18 | -32.57355 | d18 | air |  |
| 19 | -20.56363 | 2 | 1.801 / 34.9 | element 11 |
| 20 | -34.41474 | 1 | air |  |
| 21 | 89.46436 | 6 | 1.59201 / 67 | element 12 |
| 22 | -24.96683 | d22 | air | asphere |
| 23 | -34.33374 | 3.425 | 1.55332 / 71.7 | element 13 |
| 24 | -23.28316 | 4.52 | air | asphere |
| 25 | -24.47581 | 1.5 | 1.61881 / 63.9 | element 14 |
| 26 | 132.00709 | d26 | air |  |
| 27 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 1.93492E-05 | 2.97056E-08 | 3.40451E-11 | 1.36704E-13 |
| 11 | 0 | -5.53738E-06 | 5.67727E-10 | 5.02317E-11 | -4.30689E-13 |
| 22 | 0 | 1.49131E-05 | -1.16787E-08 | 1.79818E-12 | -2.00447E-13 |
| 24 | 0 | 3.34976E-06 | 2.85281E-08 | -3.37056E-11 | 3.81301E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 14.06 | mm | 0.0562 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.6 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 26.434 | mm | 0.106 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 33.679 | mm | 0.135 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
