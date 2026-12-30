# Zoom lens, 13 elements, 5.17 to 17.25 mm, f/3.79 to 4.98

- lens: US8411361B2/example-1
- source: US8411361B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 17.25
- f_number: 3.79 to 4.98
- half_field_deg: 40.03 to 12.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, and optical apparatus and method for
forming an image of an object using the zoom lens". It has 13 elements and 5 aspheric surfaces. The
focal length is 5.17 to 17.25 mm at f/3.79 to 4.98, with a half field of 40.03 to 12.87 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.79 | 40.035 | 0.8 | 7.5424 | 7.9283 | 4.1114 | 0.600458 |
| 2 | 11.0537 | 4.2 | 19.82 | 5.5036 | 2.8387 | 3.6819 | 8.3578 | 0.601969 |
| 3 | 17.25 | 4.98 | 12.865 | 7.1424 | 1.2 | 1.0248 | 11.0146 | 0.606643 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.1535 | 0.85 | 1.84666 / 23.78 | element 1 |
| 2 | 9.0578 | 1.14 | air |  |
| 3 | 13.4761 | 1.81 | 1.497 / 81.54 | element 2 |
| 4 | 28.2319 | 0.83 | air |  |
| 5 | infinity | 8.2 | 1.83481 / 42.71 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 17.0331 | 2.4 | 1.76802 / 49.24 | element 3, asphere |
| 8 | -18.1329 | d8 | air | asphere |
| 9 | -252.7177 | 0.8 | 1.83441 / 37.28 | element 4 |
| 10 | 6.1877 | 1.17 | air | asphere |
| 11 | -9.5427 | 0.8 | 1.755 / 52.32 | element 5 |
| 12 | 10.0818 | 1.32 | 1.92286 / 18.9 | element 6 |
| 13 | -96.4453 | d13 | air |  |
| 14 | infinity | 0.2 | air | stop |
| 15 | 8.6457 | 1.45 | 1.7433 / 49.32 | element 7, asphere |
| 16 | -21.2915 | 0.2 | air |  |
| 17 | 6.7323 | 1.82 | 1.58313 / 59.37 | element 8 |
| 18 | -6.1296 | 0.8 | 1.883 / 40.76 | element 9 |
| 19 | 6.7554 | d19 | air |  |
| 20 | 12.9217 | 3 | 1.59201 / 67.02 | element 10, asphere |
| 21 | -5.7 | 0.8 | 1.84666 / 23.78 | element 11 |
| 22 | -9.4333 | d22 | air |  |
| 23 | 23.5838 | 2.23 | 1.48749 / 70.23 | element 12 |
| 24 | -6.7713 | 1.2 | 1.90366 / 31.31 | element 13 |
| 25 | -177.2712 | 0.6 | air |  |
| 26 | infinity | 0.6 | 1.54437 / 70.51 |  |
| 27 | infinity | 1.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 1.1186 | -1.225E-04 | 2.48E-06 | -1.0975E-07 | 2.2767E-09 |
| 8 | -7.6722 | -1.7284E-04 | 3.8696E-06 | -1.1935E-07 | 2.2733E-09 |
| 10 | -8.587 | 4.1078E-03 | -2.6754E-04 | 1.2906E-05 | -1.1196E-07 |
| 15 | -9.926 | 1.9632E-03 | -8.5037E-05 | 5.8409E-06 | -2.3851E-07 |
| 20 | -3.4156 | -9.4016E-05 | 1.0613E-05 | -7.4403E-07 | 2.1518E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5999 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.035 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.0537 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5999 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.82 deg, position 2 | 4.05 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.25 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6003 | mm | 0.00863 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.865 deg, position 3 | 4.05 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih_1` (calculated 3.9478): the printed height may be that of the image sensor,
  or a rounded field angle.
- **Doubtful value** `ih_2` (calculated 3.8366): the printed height is that without distortion.
- **Corrected misprint:** the aspheric term A10 of surface 7 is 2.2767E-09, not -2.2767E-09; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 1.2, 2.6, 2.5, 18; at position 2 2.6, 3.3, 4.4, 60; at position 3
  1.1, 2.6, 4, 21 micrometers (rms radius); with the printed value they are 1.2, 2.8, 8.1, 120; 2.5,
  19, 90, 347; 1.8, 43, 123, 361. No other single wrong digit, sign or power of ten in the table
  does as well, and the printed focal lengths don't depend on this value.
