# Camera lens, 13 elements, 51.6 mm, f/1.85

- lens: US12386162B2/example-7
- source: US12386162B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.85
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 3 aspheric surfaces. The focal length is 51.6
mm at f/1.85, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.97401 | 3.464 | 1.6727 / 32.2 | element 1 |
| 2 | 49.6107 | 3.386 | 1.94595 / 18 | element 2 |
| 3 | 104.71966 | 2.977 | air |  |
| 4 | -171.07801 | 4.99 | 1.72916 / 54.6 | element 3 |
| 5 | -45.04067 | 0.2 | air |  |
| 6 | 34.58722 | 0.1 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 35.08925 | 6.046 | 1.804 / 46.6 | element 5 |
| 8 | 271.36284 | 0.2 | air |  |
| 9 | 30.75373 | 7.301 | 1.59319 / 67.9 | element 6 |
| 10 | -109.57751 | 1.5 | 1.64769 / 33.7 | element 7 |
| 11 | 21.09749 | 5.107 | air |  |
| 12 | infinity | 10.322 | air | stop |
| 13 | infinity | 2.7 | air |  |
| 14 | -23.42611 | 1.1 | 1.64769 / 33.7 | element 8 |
| 15 | 1293.8389 | 0.2 | air |  |
| 16 | 96.25206 | 5 | 1.77377 / 47.2 | element 9, asphere |
| 17 | -33.63182 | 2.984 | air | asphere |
| 18 | -84.68095 | 6.4 | 1.49782 / 82.6 | element 10 |
| 19 | -24.24361 | 5.645 | air |  |
| 20 | -198.33414 | 2.923 | 1.94595 / 18 | element 11 |
| 21 | -66.60448 | 2 | 1.64769 / 33.7 | element 12 |
| 22 | -1255.7268 | 2.962 | air |  |
| 23 | -53.07631 | 2 | 1.64769 / 33.7 | element 13 |
| 24 | infinity | 10.5 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 26 | infinity | 0.999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -9.44039E-07 | -7.11276E-10 | 1.77477E-12 | -1.4909E-15 |
| 16 | 0 | -7.09863E-07 | 1.39281E-08 | -7.11118E-11 | -9.85203E-14 |
| 17 | 0 | 1.29E-05 | 1.77E-08 | 4.64016E-11 | -4.30856E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from surface 24 |  | 13.099 | mm | 0.0524 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus, surface of the back focus.
- BF 13.099 is measured from surface 24, the flat rear face of the last lens; BFa is the same
  distance with the 1.6 filter taken in air.
