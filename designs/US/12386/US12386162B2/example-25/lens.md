# Camera lens, 9 elements, 50.81 mm, f/1.85

- lens: US12386162B2/example-25
- source: US12386162B2
- example: Example 25, TABLE-US-00025 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.81
- f_number: 1.85
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 9 elements and 3 aspheric surfaces. The focal length is 50.81
mm at f/1.85, with a half field of 23.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.70279 | 2 | 1.6727 / 32.2 | element 1 |
| 2 | 958.65257 | 2.567 | air |  |
| 3 | -87.1805 | 3.5 | 1.72916 / 54.6 | element 2 |
| 4 | -45.33683 | 0.1 | air |  |
| 5 | 28.25675 | 6.5 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 735.50092 | 0.365 | air |  |
| 7 | 28.50942 | 2.465 | 1.6727 / 32.2 | element 4 |
| 8 | 19.47871 | 6.238 | air |  |
| 9 | infinity | 14.286 | air | stop |
| 10 | -21.86257 | 2 | 1.497 / 81.6 | element 5 |
| 11 | -18.15776 | 0.5 | air |  |
| 12 | -17.46272 | 1.1 | 1.6727 / 32.2 | element 6 |
| 13 | -78.54612 | 0.2 | air |  |
| 14 | 259.64263 | 6.5 | 1.75501 / 51.2 | element 7, asphere |
| 15 | -23.47358 | 11.261 | air | asphere |
| 16 | 45.54867 | 2.5 | 1.94595 / 18 | element 8 |
| 17 | 56.06952 | 6.419 | air |  |
| 18 | -49.21248 | 1.9 | 1.84666 / 23.8 | element 9 |
| 19 | infinity | 7 | air |  |
| 20 | infinity | 1.6 | 1.5168 / 63.9 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.06009E-06 | -3.83923E-09 | 3.08021E-12 | -1.31813E-14 |
| 14 | 0 | -2.38445E-06 | -7.07397E-10 | 4.93804E-11 | -6.99716E-14 |
| 15 | 0 | 6.0725E-06 | 1.41158E-08 | -5.03385E-11 | 2.68237E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.81 | mm | 0.203 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.1 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from surface 19 |  | 9.6 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus, surface of the back focus.
- BF 9.6 is measured from surface 19, the flat rear face of the last lens; BFa is the same distance
  with the 1.6 filter taken in air.
