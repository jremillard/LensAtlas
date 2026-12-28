# Camera lens, 11 elements, 85 mm, f/1.85

- lens: US12386162B2/example-30
- source: US12386162B2
- example: Example 30, TABLE-US-00030 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.85
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 11 elements and one aspheric surface. The focal length is 85
mm at f/1.85, with a half field of 14.2 degrees.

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
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.95148 | 2.5 | 1.6727 / 32.2 | element 1 |
| 2 | -131.91024 | 0.3 | air |  |
| 3 | 85.64889 | 4 | 1.94595 / 18 | element 2 |
| 4 | 120.40884 | 0.3 | air |  |
| 5 | 115.73186 | 7 | 1.59282 / 68.6 | element 3 |
| 6 | -191.64403 | 0.1 | air |  |
| 7 | 48.88487 | 5 | 1.804 / 46.6 | element 4 |
| 8 | 63.21824 | 0.2 | air |  |
| 9 | 40 | 10.246 | 1.59282 / 68.7 | element 5 |
| 10 | -287.5151 | 2.5 | 1.6727 / 32.2 | element 6 |
| 11 | 26.35774 | 7.011 | air |  |
| 12 | infinity | 20.672 | air | stop |
| 13 | -28.44113 | 1.5 | 1.64769 / 33.7 | element 7 |
| 14 | -287.07114 | 1.5 | air |  |
| 15 | 102.0403 | 5 | 1.77377 / 47.2 | element 8 |
| 16 | -53.66013 | 1.5 | air | asphere |
| 17 | -88.84311 | 4.5 | 1.497 / 81.6 | element 9 |
| 18 | -33.17367 | 15.892 | air |  |
| 19 | -397.22387 | 4 | 1.94595 / 18 | element 10 |
| 20 | -86.37143 | 4.578 | air |  |
| 21 | -52.43868 | 2 | 1.64769 / 33.7 | element 11 |
| 22 | 143.09995 | 11.943 | air |  |
| 23 | infinity | 2 | 1.5168 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 4.49957E-06 | 4.10925E-09 | -1.26128E-11 | 2.42467E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00030 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 14.943 | mm | 0.0598 | printed | TABLE-US-00030 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.2 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
