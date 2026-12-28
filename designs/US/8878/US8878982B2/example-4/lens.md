# Zoom lens, 12 elements, 4.61 to 45.96 mm, f/1.44 to 3

- lens: US8878982B2/example-4
- source: US8878982B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 45.96
- f_number: 1.44 to 3
- half_field_deg: 27.05 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.61 to 45.96 mm at
f/1.44 to 3, with a half field of 27.05 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 1.44 | 27.05 | 0.79 | 11.78 | 12.83 | 5.49 | 1.69 | 4.007144 |
| 2 | 18.97 | 2.6 | 6.79 | 16.27 | 3.33 | 5.8 | 2.86 | 4.32 | 4.00941 |
| 3 | 45.96 | 3 | 2.8 | 21.71 | 2 | 1.7 | 5.69 | 1.49 | 4.010584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.549 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 19.583 | 3.5 | 1.60311 / 60.6 | element 2 |
| 3 | 95.535 | 0.25 | air |  |
| 4 | 24.751 | 2.29 | 1.804 / 46.6 | element 3 |
| 5 | 88.129 | d5 | air |  |
| 6 | 35.581 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 6.075 | 3.33 | air |  |
| 8 | -22.253 | 0.6 | 1.60311 / 60.6 | element 5 |
| 9 | 17.522 | 0.2 | air |  |
| 10 | 11.393 | 1.97 | 1.92286 / 18.9 | element 6 |
| 11 | 30.141 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 23.569 | 2.21 | 1.72903 / 54 | element 7, asphere |
| 14 | -23.471 | 0.3 | air | asphere |
| 15 | -288.915 | 0.87 | 1.84666 / 23.9 | element 8 |
| 16 | 19.769 | 0.94 | air |  |
| 17 | 16.62 | 4.65 | 1.6968 / 55.5 | element 9 |
| 18 | -14.441 | 1.79 | air |  |
| 19 | -65.099 | 1 | 1.59282 / 68.6 | element 10 |
| 20 | 9.559 | d20 | air |  |
| 21 | 13.786 | 3.32 | 1.804 / 46.6 | element 11 |
| 22 | -11.204 | 0.87 | 1.92286 / 18.9 | element 12 |
| 23 | -39.171 | d23 | air |  |
| 24 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 |
|---|---|---|---|
| 13 | -16.38 | -7.113E-06 | -3.915E-07 |
| 14 | -4.473 | -2.763E-07 | -1.853E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.96 | mm | 0.0278 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.05 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 18.97 | mm | 0.0759 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.79 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 45.96 | mm | 0.184 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.77 | mm | 0.0271 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
