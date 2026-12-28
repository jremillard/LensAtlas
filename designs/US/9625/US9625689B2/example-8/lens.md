# Camera lens, 13 elements, 28 mm, f/1.84

- lens: US9625689B2/example-8
- source: US9625689B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 1.84
- half_field_deg: 38.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus equipped
therewith, and method for manufacturing optical system". It has 13 elements and 2 aspheric surfaces.
The focal length is 28 mm at f/1.84, with a half field of 38.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 2.4 | 1.741 / 52.67 | element 1 |
| 2 | 25.947 | 5 | air |  |
| 3 | 46.077 | 2.1 | 1.7725 / 49.6 | element 2 |
| 4 | 28.597 | 0.2 | 1.55389 / 38.09 | element 3 |
| 5 | 23.872 | 9.01 | air | asphere |
| 6 | 87.112 | 3.61 | 1.90366 / 31.31 | element 4 |
| 7 | 18648.952 | 0.2 | air |  |
| 8 | 58.326 | 3.81 | 1.90366 / 31.31 | element 5 |
| 9 | 250.749 | 4 | air |  |
| 10 | -70.091 | 1.3 | 1.60614 / 37.9 | element 6 |
| 11 | 48.211 | 4.02 | 1.74397 / 44.85 | element 7 |
| 12 | 986.837 | 8.08 | air |  |
| 13 | infinity | 0.1 | air | stop |
| 14 | 59.349 | 5.59 | 1.741 / 52.67 | element 8 |
| 15 | -45.974 | 1.3 | 2.00069 / 25.46 | element 9 |
| 16 | -61.044 | 16.05 | air |  |
| 17 | -25.065 | 2.5 | 1.84666 / 23.78 | element 10 |
| 18 | 118.919 | 8 | 1.7725 / 49.6 | element 11 |
| 19 | -71.765 | 1.23 | air | asphere |
| 20 | -109.608 | 2.93 | 1.72916 / 54.66 | element 12 |
| 21 | -45.839 | 0.2 | air |  |
| 22 | -156.67 | 4.67 | 1.804 / 46.57 | element 13 |
| 23 | -32.339 | 38.195138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1.1053 | -1.44211E-06 | -3.86598E-09 | -6.08176E-13 |
| 19 | 2.3545 | 1.14404E-05 | 2.95647E-09 | -8.75837E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.2 | mm | 0.153 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.25 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
