# Camera lens, 5 elements, 36.05 mm, f/2.92

- lens: US8867146B2/example-2
- source: US8867146B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.05
- f_number: 2.92
- half_field_deg: 31.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 5 elements and 2 aspheric surfaces.
The focal length is 36.05 mm at f/2.92, with a half field of 31.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.846 | 2.2 | 1.6779 / 54.89 | element 1, conic |
| 2 | 12.504 | 2 | air | asphere |
| 3 | 18.8091 | 2.3 | 1.883 / 40.76 | element 2 |
| 4 | 58.5951 | 0.7 | air |  |
| 5 | infinity | 3.3 | air |  |
| 6 | infinity | 4.0805 | air | stop |
| 7 | infinity | 3.25 | air |  |
| 8 | -11.661 | 1.95 | 1.8081 / 22.76 | element 3 |
| 9 | -28.139 | 5.35 | 1.755 / 52.32 | element 4 |
| 10 | -14.0532 | 0.2 | air |  |
| 11 | 96.6797 | 4.6 | 1.59319 / 67.05 | element 5 |
| 12 | -45.3228 | 38.2938 | air | asphere |
| 13 | infinity | 2 | 1.5168 / 64.12 |  |
| 14 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.065 | 0 | 0 | 0 | 0 |
| 2 | 0.8211 | -5.9269E-05 | -9.5098E-07 | 9.7775E-09 | -2.2897E-10 |
| 12 | 6.1423 | 1.9195E-05 | 9.0461E-09 | 1.4126E-10 | -5.3447E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.05 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 41.39 | mm | 0.166 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.47 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
