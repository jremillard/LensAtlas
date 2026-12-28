# Camera lens, 5 elements, 23.65 mm, f/2.83

- lens: US8896941B2/table-5
- source: US8896941B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.65
- f_number: 2.83
- half_field_deg: 31.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Image capturing lens, optical apparatus having
same, and method for manufacturing image-capturing lens". It has 5 elements and 2 aspheric surfaces.
The focal length is 23.65 mm at f/2.83, with a half field of 31.06 degrees.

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
- Half field: 31.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8248 | 1.49 | 1.6779 / 54.89 | element 1 |
| 2 | 8.4932 | 1.33 | air | asphere |
| 3 | 11.9898 | 3.15 | 1.883 / 40.76 | element 2 |
| 4 | 41.9602 | 1.33 | air |  |
| 5 | infinity | 2.32 | air |  |
| 6 | infinity | 3.0711 | air | stop |
| 7 | infinity | 1.66 | air |  |
| 8 | -8.5583 | 1.49 | 1.8081 / 22.76 | element 3 |
| 9 | -25.0429 | 4.4 | 1.755 / 52.32 | element 4 |
| 10 | -10.8285 | 0.33 | air |  |
| 11 | 41.5491 | 4.48 | 1.58913 / 61.16 | element 5 |
| 12 | -32.8459 | 17.2992 | air | asphere |
| 13 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 14 | infinity | 2.49 | air |  |
| 15 | infinity | 3.1 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.66 | air |  |
| 17 | infinity | 1.16 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.0048 | -7.7765E-05 | -1.1015E-06 | -1.8637E-09 | -2.9666E-10 |
| 12 | 4.2781 | 4.8095E-05 | 8.4234E-09 | 8.5569E-12 | -2.8256E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.65 | mm | 0.0946 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.06 deg | 14.1 | mm | 0.282 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
