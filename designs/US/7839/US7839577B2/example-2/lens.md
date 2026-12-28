# Zoom lens, 16 elements, 18.4 to 102 mm, f/3.6 to 5.5

- lens: US7839577B2/example-2
- source: US7839577B2
- example: Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102
- f_number: 3.6 to 5.5
- half_field_deg: 38.8 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical instrument
incorporating the zoom optical system, and method of manufacturing the zoom optical system". It has
16 elements and one aspheric surface. The focal length is 18.4 to 102 mm at f/3.6 to 5.5, with a
half field of 38.8 to 7.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 3.6 | 38.8 | 2.311 | 26.102 | 2.229 | 14.821 | 38.501231 |
| 2 | 57.9 | 4.9 | 13.2 | 28.682 | 7.93 | 7.652 | 9.399 | 57.178532 |
| 3 | 102 | 5.5 | 7.6 | 42.454 | 3.009 | 9.49 | 7.56 | 64.6399 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.6802 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 68.1439 | 6.4 | 1.603112 / 60.67 | element 2 |
| 3 | -10706.077 | 0.1 | air |  |
| 4 | 59.5915 | 4.4 | 1.696797 / 55.52 | element 3 |
| 5 | 197.1533 | d5 | air |  |
| 6 | 208.8051 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 138.7145 | 1.2 | 1.834807 / 42.72 | element 5 |
| 8 | 14.0334 | 5.968 | air |  |
| 9 | -103.8829 | 1 | 1.834807 / 42.72 | element 6 |
| 10 | 30.7134 | 0.3 | air |  |
| 11 | 23.1806 | 5.4 | 1.84666 / 23.78 | element 7 |
| 12 | -52.0011 | 0.402 | air |  |
| 13 | -37.9623 | 1 | 1.834807 / 42.72 | element 8 |
| 14 | 234.4892 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 27.4176 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 16.5023 | 3.6 | 1.49782 / 82.52 | element 10 |
| 18 | -35.1294 | 0.2 | air |  |
| 19 | 29.3619 | 2 | 1.670029 / 47.24 | element 11 |
| 20 | 146.7659 | d20 | air |  |
| 21 | -47.7153 | 0.8 | 1.696797 / 55.52 | element 12 |
| 22 | 13.761 | 2.2 | 1.85026 / 32.35 | element 13 |
| 23 | 34.5975 | d23 | air |  |
| 24 | -185.952 | 3.6 | 1.5168 / 64.1 | element 14 |
| 25 | -22.8194 | 0.2 | air |  |
| 26 | 51.1331 | 6.5 | 1.48749 / 70.41 | element 15 |
| 27 | -17.762 | 1.2 | 1.85026 / 32.35 | element 16 |
| 28 | -61.6347 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.8664 | 9.451E-06 | -2.9267E-08 | 6.5596E-11 | -7.6576E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 57.9 | mm | 0.232 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.177 | mm | 0.229 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.2 deg, position 2 | 14 | mm | 0.28 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.639 | mm | 0.259 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.6 deg, position 3 | 14 | mm | 0.28 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, Abbe numbers.
