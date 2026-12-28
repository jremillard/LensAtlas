# Zoom lens, 9 elements, 5.09 to 49.16 mm, f/3.23 to 6

- lens: US7885013B2/example-3
- source: US7885013B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.09 to 49.16
- f_number: 3.23 to 6
- half_field_deg: 40.46 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.09 to 49.16 mm at
f/3.23 to 6, with a half field of 40.46 to 4.49 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.23 | 40.46 | 0.18 | 16.03 | 2.8 | 3.99 |
| 2 | 8.83 | 4.16 | 23.585 | 3.42 | 12.14 | 7.98 | 3.36 |
| 3 | 15.82 | 4.93 | 13.445 | 8.36 | 8.57 | 11.59 | 3.67 |
| 4 | 28.27 | 5.67 | 7.715 | 12.73 | 5.7 | 15.14 | 3.36 |
| 5 | 49.16 | 6 | 4.49 | 16.17 | 1.75 | 16.56 | 3.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.863 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.312 | 0.1 | air |  |
| 3 | 17.21 | 3.62 | 1.7725 / 49.6 | element 2 |
| 4 | -191.434 | d4 | air | asphere |
| 5 | -246.633 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 6.889 | 2.58 | air | asphere |
| 7 | -335.277 | 1.62 | 2.10225 / 16.79 | element 4 |
| 8 | -19.22 | 0.1 | air |  |
| 9 | -17.266 | 0.8 | 1.83481 / 42.71 | element 5 |
| 10 | 57.203 | d10 | air | asphere |
| 11 | infinity | 0.3 | air | stop |
| 12 | 5.805 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 13 | -19.58 | 0.12 | air | asphere |
| 14 | 5.46 | 1.46 | 1.497 / 81.54 | element 7 |
| 15 | 36.68 | 0.78 | 2.0033 / 28.27 | element 8 |
| 16 | 3.621 | d16 | air |  |
| 17 | 30.856 | 2.96 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -14.638 | d18 | air | asphere |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 7.3461E-06 | 3.10401E-09 | -2.13114E-10 | 1.2124E-12 |
| 5 | 9.661 | 1.06284E-05 | -1.57115E-06 | 3.70202E-08 | -2.77466E-10 |
| 6 | 0.42 | 2.60126E-05 | 4.72986E-06 | -4.04118E-07 | 3.4161E-09 |
| 10 | -1.493 | -3.503E-04 | -1.64241E-06 | 1.22037E-07 | -6.35735E-09 |
| 12 | 1.007 | -1.10618E-03 | -2.7754E-05 | -2.42568E-06 | 9.10635E-09 |
| 13 | -5.208 | 3.37105E-04 | 9.77823E-06 | -2.56919E-06 | 2.7429E-07 |
| 17 | 0 | 6.21981E-05 | -2.54082E-06 | 0 | 0 |
| 18 | 0 | 1.38383E-04 | -5.28746E-06 | 5.23493E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.45 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.46 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.83 | mm | 0.0353 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.81 | mm | 0.0192 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.585 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 15.82 | mm | 0.0633 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.13 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.445 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 28.27 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.715 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 49.16 | mm | 0.197 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.68 | mm | 0.0246 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.49 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_4` (calculated 4.79684): printed BF differs from the paraxial focus of the
  printed spaces by up to 0.07 mm (printed BF equals the sum of the image-side spaces, lens file
  matches the table).
