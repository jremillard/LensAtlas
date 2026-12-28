# Camera lens, 12 elements, 37.63 mm, f/1.85

- lens: US12386162B2/example-11
- source: US12386162B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.63
- f_number: 1.85
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 12 elements and 4 aspheric surfaces. The focal length is 37.63
mm at f/1.85, with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -662.8316 | 3 | 1.8092 / 33.6 | element 1 |
| 2 | 33.87219 | 9.404 | air |  |
| 3 | -109.33916 | 3 | 1.48749 / 70.4 | element 2 |
| 4 | 89.77072 | 4 | 1.94595 / 18 | element 3 |
| 5 | 317.57072 | 1.945 | air |  |
| 6 | 44.26915 | 8.5 | 1.48749 / 70.4 | element 4 |
| 7 | -112.47821 | 3.972 | air |  |
| 8 | 41.20576 | 6.5 | 1.804 / 46.6 | element 5, asphere |
| 9 | -255.27183 | 0.2 | air |  |
| 10 | 26.75656 | 9 | 1.59319 / 67.9 | element 6 |
| 11 | -57.15784 | 1.5 | 1.6727 / 32.2 | element 7 |
| 12 | 17.14008 | 5.399 | air |  |
| 13 | infinity | 11.387 | air | stop |
| 14 | infinity | 3 | air |  |
| 15 | -21.57444 | 1 | 1.6727 / 32.2 | element 8 |
| 16 | -1291.1457 | 0.2 | air |  |
| 17 | 157.44017 | 4.5 | 1.77377 / 47.2 | element 9, asphere |
| 18 | -44.84339 | 0.2 | air | asphere |
| 19 | 155.77289 | 9 | 1.59319 / 67.9 | element 10 |
| 20 | -25.32306 | 3.456 | air |  |
| 21 | 71.98835 | 3 | 1.94595 / 18 | element 11 |
| 22 | 81.46254 | 6.736 | air |  |
| 23 | -41.56282 | 1.5 | 1.64769 / 33.7 | element 12, asphere |
| 24 | -168.89768 | 7 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.90145E-06 | -9.52591E-10 | -1.08708E-12 | -6.77034E-16 |
| 17 | 0 | 6.23513E-06 | -1.23942E-08 | 3.34827E-11 | -3.01713E-13 |
| 18 | 0 | 1.88293E-05 | 1.24857E-08 | 2.84962E-11 | -3.23051E-13 |
| 23 | 0 | 5.43854E-06 | -1.52554E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.63 | mm | 0.151 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
