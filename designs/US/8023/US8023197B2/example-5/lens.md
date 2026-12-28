# Zoom lens, 11 elements, 6.36 to 60.69 mm, f/3.09 to 4.86

- lens: US8023197B2/example-5
- source: US8023197B2
- example: Numerical Example 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.36 to 60.69
- f_number: 3.09 to 4.86
- half_field_deg: 31.1 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera with the same". It has
11 elements and 4 aspheric surfaces. The focal length is 6.36 to 60.69 mm at f/3.09 to 4.86, with a
half field of 31.1 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.36 | 3.09 | 31.1 | 0.76 | 10.79 | 15.32 | 10.47 | 6.77 | 0.147681 |
| 2 | 22 | 3.91 | 10.1 | 7.16 | 4.4 | 3.83 | 19.01 | 9.66 | 0.151479 |
| 3 | 60.69 | 4.86 | 3.6 | 11.37 | 0.3 | 0.5 | 29.06 | 2.95 | 0.123757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.807 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 20.453 | 4.82 | 1.59201 / 67 | element 2 |
| 3 | -611.396 | 0.05 | air |  |
| 4 | 20.069 | 3.18 | 1.7725 / 49.6 | element 3 |
| 5 | 89.142 | d5 | air |  |
| 6 | 233.36 | 0.7 | 2.16 / 33 | element 4 |
| 7 | 8.457 | 3.22 | air |  |
| 8 | -14.855 | 0.7 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 88.298 | 0.05 | air |  |
| 10 | 23.504 | 1.71 | 2.2 / 15 | element 6 |
| 11 | -629.271 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 11.426 | 3.73 | 1.6935 / 53.2 | element 7, asphere |
| 16 | -54.07 | 2.44 | air | asphere |
| 17 | -621.928 | 0.7 | 1.76182 / 26.5 | element 8 |
| 18 | 10.119 | 1.61 | air |  |
| 19 | 24.485 | 2.03 | 1.61272 / 58.7 | element 9 |
| 20 | -25.706 | d20 | air |  |
| 21 | 15.917 | 2.4 | 1.6968 / 55.5 | element 10, asphere |
| 22 | -63.287 | 0.6 | 1.84666 / 23.8 | element 11 |
| 23 | 86.993 | d23 | air |  |
| 24 | infinity | 0.31 | 1.54427 / 70.6 |  |
| 25 | infinity | 0.5 | 1.494 / 75 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.189552 | -7.07813E-06 | 3.2658E-07 | -2.72063E-08 | 1.21881E-10 |
| 15 | -0.386616 | -5.99913E-05 | -5.94241E-07 | -2.36019E-08 | 0 |
| 16 | 0 | -1.21343E-05 | -9.12993E-07 | -2.5759E-08 | 0 |
| 21 | 0.272477 | 1.0898E-05 | 9.69793E-08 | -4.3076E-09 | 1.13668E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.36 | mm | 0.0254 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.14 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.1 deg, position 1 | 3.95 | mm | 0.079 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.14 | mm | 0.011 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.1 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 60.69 | mm | 0.243 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.14 | mm | 0.0303 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.6 deg, position 3 | 3.65 | mm | 0.073 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 0.147681): printed BF 0.14 against 0.148 from rounded
  spaces.
- **Doubtful values** `ih_1` (calculated 3.53582), `ih_3` (calculated 3.8825): the printed height
  may be that of the image sensor, or a rounded field angle.
- **Doubtful value** `bf_2` (calculated 0.151479): printed BF 0.14 against 0.151 from rounded
  spaces.
