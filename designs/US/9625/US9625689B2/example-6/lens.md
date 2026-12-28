# Camera lens, 16 elements, 29 mm, f/1.45

- lens: US9625689B2/example-6
- source: US9625689B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 1.45
- half_field_deg: 37.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus equipped
therewith, and method for manufacturing optical system". It has 16 elements and 2 aspheric surfaces.
The focal length is 29 mm at f/1.45, with a half field of 37.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.989 | 2.4 | 1.741 / 52.67 | element 1 |
| 2 | 29.526 | 6.92 | air |  |
| 3 | 72.211 | 2.1 | 1.7725 / 49.6 | element 2 |
| 4 | 38.041 | 0.2 | 1.55389 / 38.09 | element 3 |
| 5 | 35.056 | 12.5 | air | asphere |
| 6 | -43.678 | 3.98 | 1.744 / 44.78 | element 4 |
| 7 | -43.282 | 0.2 | air |  |
| 8 | 91.966 | 5.5 | 1.74806 / 50 | element 5 |
| 9 | -104.422 | 3.59 | air |  |
| 10 | -55 | 2.51 | 1.48749 / 70.4 | element 6 |
| 11 | -41.353 | 1.5 | 1.51742 / 52.31 | element 7 |
| 12 | -63.431 | 0.2 | air |  |
| 13 | -125.764 | 1.3 | 1.48749 / 70.4 | element 8 |
| 14 | 41.948 | 0.33 | air |  |
| 15 | 43.787 | 3.35 | 1.834 / 37.16 | element 9 |
| 16 | 93.37 | 9.74 | air |  |
| 17 | 40.425 | 4.23 | 1.6968 / 55.52 | element 10 |
| 18 | 145.955 | 0.2 | air |  |
| 19 | 38.368 | 6.26 | 1.6968 / 55.52 | element 11 |
| 20 | -160.073 | 0.2 | air |  |
| 21 | 263.236 | 1.3 | 1.61266 / 44.46 | element 12 |
| 22 | 26.332 | 5 | air |  |
| 23 | infinity | 5 | air | stop |
| 24 | -25.587 | 1.3 | 1.78472 / 25.68 | element 13 |
| 25 | 43.936 | 5.35 | 1.7725 / 49.6 | element 14 |
| 26 | -83.081 | 2.23 | air | asphere |
| 27 | 344.521 | 4.42 | 1.755 / 52.31 | element 15 |
| 28 | -50.243 | 0.2 | air |  |
| 29 | -102.612 | 4.73 | 1.7725 / 49.61 | element 16 |
| 30 | -33.734 | 37.31994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.8446 | 2.0939E-07 | -8.0112E-10 | -1.9789E-12 |
| 26 | -40.1094 | 5.0595E-06 | 2.8635E-08 | -4.4389E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.32 | mm | 0.149 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.35 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
