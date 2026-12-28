# Zoom lens, 9 elements, 5.41 to 52.098 mm, f/3.95 to 6.27

- lens: US8767312B2/example-3
- source: US8767312B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.41 to 52.098
- f_number: 3.95 to 6.27
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length
is 5.41 to 52.098 mm at f/3.95 to 6.27. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.41 | 3.954 | not given | 0.251 | 16.156 | 6.983 | 3.132 |
| 2 | 16.789 | 5.381 | not given | 5.387 | 5.931 | 6.124 | 10.028 |
| 3 | 52.098 | 6.271 | not given | 11.468 | 0.8 | 15.104 | 5.015 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2782 | 0.6502 | 1.94595 / 17.98 | element 1 |
| 2 | 11.2423 | 3.0229 | 1.6779 / 55.34 | element 2 |
| 3 | -73816.9294 | d3 | air | asphere |
| 4 | 82.6376 | 0.6393 | 1.883 / 40.76 | element 3 |
| 5 | 5.118 | 2.1872 | air |  |
| 6 | -38.9398 | 0.5643 | 1.7432 / 49.34 | element 4 |
| 7 | 9.3716 | 0.3633 | air | asphere |
| 8 | 6.6523 | 1.2348 | 1.6298 / 19.2 | element 5, asphere |
| 9 | 48.8218 | d9 | air |  |
| 10 | infinity | -0.35 | air | stop |
| 11 | 5.677 | 1.5 | 1.51633 / 64.14 | element 6, asphere |
| 12 | -13.6326 | 0.1 | air | asphere |
| 13 | 4.3843 | 1.4155 | 1.6779 / 50.72 | element 7 |
| 14 | 13.8824 | 0.3961 | 2.0033 / 28.27 | element 8 |
| 15 | 3.3901 | d15 | air |  |
| 16 | 13.8743 | 1.6 | 1.497 / 81.54 | element 9, asphere |
| 17 | -908.1765 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.14759E-05 | 2.21108E-08 | -1.31981E-09 | 1.18716E-11 |
| 7 | 1.861 | -1.49755E-03 | 3.7289E-05 | -9.74767E-07 | 0 |
| 8 | -1.68 | -6.84639E-04 | 4.18018E-05 | -5.50154E-07 | 0 |
| 11 | 0 | -7.39357E-04 | 2.58199E-05 | 0 | 0 |
| 12 | 0 | 2.67649E-04 | -5.51889E-06 | 1.17249E-05 | -1.05257E-06 |
| 16 | 0 | -6.64758E-04 | 3.07346E-05 | -2.37901E-06 | 0 |
| 17 | 0 | -5.81441E-04 | 2.07326E-05 | -1.99372E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.41 | mm | 0.0216 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.664 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.789 | mm | 0.0672 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.555 | mm | 0.0462 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 52.098 | mm | 0.208 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.559 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 3.83 mm at position 1: no field angle is given for it.
- Image height 3.83 mm at position 2: no field angle is given for it.
- Image height 3.83 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
