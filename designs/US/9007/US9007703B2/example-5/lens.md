# Camera lens, 9 elements, 40 mm, f/2.87

- lens: US9007703B2/example-5
- source: US9007703B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.87
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 9 elements and one aspheric surface.
The focal length is 40 mm at f/2.87, with a half field of 20.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.504 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.0832 | 3.5 | 1.882997 / 40.76 | element 1 |
| 2 | 289.4752 | 1.5 | 1.51633 / 64.14 | element 2 |
| 3 | 13.0001 | 12.5 | air | asphere |
| 4 | 39.0426 | 6.1 | 1.699998 / 48.08 | element 3 |
| 5 | -14.3688 | 1.5 | 1.581439 / 40.75 | element 4 |
| 6 | 193.6469 | 2.5 | air |  |
| 7 | infinity | 8 | air | stop |
| 8 | -36.6799 | 1.4 | 1.755199 / 27.51 | element 5 |
| 9 | 46.3094 | 1.7 | air |  |
| 10 | -75.9583 | 3.3 | 1.729157 / 54.68 | element 6 |
| 11 | -28.3466 | 0.24 | air |  |
| 12 | 54.4214 | 3.9 | 1.729157 / 54.68 | element 7 |
| 13 | -36.7891 | 2 | air | conic |
| 14 | -134.952 | 1.6 | 1.804 / 46.57 | element 8 |
| 15 | 44.8591 | 1 | air | conic |
| 16 | 95.5721 | 3.6 | 1.72 / 41.98 | element 9 |
| 17 | -56.128 | 39.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 3 | 0 | -4.37302E-09 |
| 13 | 0.1778 | 0 |
| 15 | -0.2335 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.819 | mm | 0.159 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.504 deg | 15 | mm | 0.3 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
