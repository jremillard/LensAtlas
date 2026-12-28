# Camera lens, 17 elements, 10.3 mm, f/4.7

- lens: US8605362B2/example-3
- source: US8605362B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 4.7
- half_field_deg: 39.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method
for manufacturing zoom lens system". It has 17 elements and one aspheric surface. The focal length
is 10.3 mm at f/4.7, with a half field of 39.05 degrees.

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
- Half field: 39.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.5566 | 1.6 | 1.85026 / 32.35 | element 1 |
| 2 | 39.0403 | 8.2 | 1.49782 / 82.51 | element 2 |
| 3 | -273.4518 | 0.1 | air |  |
| 4 | 33.7862 | 4.8 | 1.729157 / 54.66 | element 3 |
| 5 | 111.7851 | 0.81 | air |  |
| 6 | 114.8189 | 1 | 1.816 / 46.62 | element 4, asphere |
| 7 | 10.7372 | 5.676 | air |  |
| 8 | -53.6644 | 0.8 | 1.816 / 46.62 | element 5 |
| 9 | 36.5687 | 0.2 | air |  |
| 10 | 17.823 | 4 | 1.84666 / 23.78 | element 6 |
| 11 | -53.3504 | 0.342 | air |  |
| 12 | -43.0589 | 1 | 1.834807 / 42.72 | element 7 |
| 13 | 33.3093 | 29.126 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 32.736 | 0.8 | 1.85026 / 32.35 | element 8 |
| 16 | 15.8207 | 2.5 | 1.59319 / 67.9 | element 9 |
| 17 | -24.5965 | 0.1 | air |  |
| 18 | 22.9169 | 2.5 | 1.518601 / 69.97 | element 10 |
| 19 | -20.0347 | 0.8 | 1.84666 / 23.78 | element 11 |
| 20 | -37.9415 | 0.801 | air |  |
| 21 | -31.8905 | 0.8 | 1.834807 / 42.72 | element 12 |
| 22 | 31.4348 | 1.419 | air |  |
| 23 | -16.4154 | 0.8 | 1.834807 / 42.72 | element 13 |
| 24 | 39.1141 | 1.8 | 1.84666 / 23.78 | element 14 |
| 25 | -18.0688 | 17.93 | air |  |
| 26 | 67.892 | 4 | 1.49782 / 82.51 | element 15 |
| 27 | -20.3825 | 4.416 | air |  |
| 28 | 32.0419 | 4 | 1.49782 / 82.51 | element 16 |
| 29 | -17.2951 | 1 | 1.85026 / 32.35 | element 17 |
| 30 | -184.446 | 27.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 12.3663 | -5.75816E-07 | -3.00768E-10 | -1.33166E-11 | 2.80156E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 27.465 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.05 deg | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: thicknesses, distance
  to the image.
