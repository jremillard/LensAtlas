# Zoom lens, 12 elements, 4.753 to 83.986 mm, f/2.92 to 5.04

- lens: US8212913B2/table-20
- source: US8212913B2
- example: Table 20, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 83.986
- f_number: 2.92 to 5.04
- half_field_deg: 38.57 to 2.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.753 to 83.986 mm at f/2.92 to
5.04, with a half field of 38.57 to 2.43 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7529 | 2.915 | 38.5682 | 0.6 | 28.9912 | 6.713 | 5.378 | 0.878778 |
| 2 | 33.0026 | 3.35985 | 6.2836 | 24.454 | 3.3558 | 4.7082 | 11.7933 | 0.870545 |
| 3 | 83.9855 | 5.03984 | 2.4305 | 29.7149 | 2.1 | 24.3615 | 3.0057 | 0.870892 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.6246 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 31.2526 | 4.3216 | 1.497 / 81.6 | element 2 |
| 3 | 4446.75167 | 0.15 | air |  |
| 4 | 27.48777 | 2.72 | 1.73593 / 51.6 | element 3 |
| 5 | 60.21619 | d5 | air |  |
| 6 | 28.96503 | 0.7 | 2.0006 / 25.5 | element 4 |
| 7 | 7.24362 | 4.317 | air |  |
| 8 | -19.98426 | 0.3 | 1.71386 / 54.5 | element 5, asphere |
| 9 | 22.37765 | 0.9366 | air | asphere |
| 10 | 17.6008 | 2.0576 | 1.92286 / 20.9 | element 6 |
| 11 | -28.82319 | 0.3 | 1.77494 / 44.9 | element 7 |
| 12 | 130.3043 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.76142 | 1.2628 | 1.69188 / 52.1 | element 8 |
| 15 | 163.49317 | 2.6496 | air |  |
| 16 | 10.57314 | 1.7636 | 1.66903 / 56.9 | element 9, asphere |
| 17 | -8.70263 | 0.4644 | 1.72619 / 32.7 | element 10 |
| 18 | 6.8785 | d18 | air |  |
| 19 | 13.99649 | 3.4247 | 1.59108 / 61.9 | element 11, asphere |
| 20 | -14.99712 | 0.3 | 1.847 / 23.8 | element 12 |
| 21 | -31.04929 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.66508E-04 | -1.15597E-05 | 1.7962E-07 | -1.39984E-09 |
| 9 | 0 | 2.47623E-04 | -1.22743E-05 | 2.02317E-07 | -1.26666E-09 |
| 16 | 0 | -2.97915E-04 | -1.99424E-06 | -3.72882E-07 | 8.76757E-09 |
| 19 | 0 | -2.54151E-05 | 1.15768E-06 | -1.5969E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7529 | mm | 0.019 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87863 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5682 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 33.0026 | mm | 0.132 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87057 | mm | 0.0165 | printed | TABLE-US-00020 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2836 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 83.9855 | mm | 0.336 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87191 | mm | 0.042 | printed | TABLE-US-00020 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4305 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
