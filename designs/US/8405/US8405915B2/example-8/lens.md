# Camera lens, 21 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-8
- source: US8405915B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 21 elements and one aspheric surface. The focal
length is 81.6 mm at f/4.6, with a half field of 14.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.4367 | 3.6 | 1.83481 / 42.7 | element 1 |
| 2 | 77.5835 | 9.1 | 1.49782 / 82.6 | element 2 |
| 3 | 1217.2505 | 0.1 | air |  |
| 4 | 98.6776 | 7.2 | 1.49782 / 82.6 | element 3 |
| 5 | 1816.6879 | 11.6403 | air |  |
| 6 | 86.845 | 3.2 | 1.84666 / 23.8 | element 4 |
| 7 | 61.4144 | 8.6 | 1.58913 / 61.2 | element 5 |
| 8 | 586.4327 | 2 | air |  |
| 9 | 1000 | 2 | 1.7905 / 45 | element 6, asphere |
| 10 | 78.7985 | 3.8 | air |  |
| 11 | -115.6092 | 2 | 1.755 / 52.3 | element 7 |
| 12 | 34.4861 | 6.2 | 1.80809 / 22.8 | element 8 |
| 13 | -217.362 | 1.5 | air |  |
| 14 | -71.6505 | 1.7 | 1.816 / 46.6 | element 9 |
| 15 | 63.5472 | 49.5877 | air |  |
| 16 | 135.7647 | 4.1 | 1.744 / 44.8 | element 10 |
| 17 | -89.5215 | 0.2 | air |  |
| 18 | 60.1055 | 6.6 | 1.618 / 63.4 | element 11 |
| 19 | -61.6315 | 1.8 | 1.84666 / 23.8 | element 12 |
| 20 | 587.4989 | 0.1 | air |  |
| 21 | 54.0842 | 2.9 | 1.48749 / 70.5 | element 13 |
| 22 | 108.0347 | 11.5139 | air |  |
| 23 | 78.4319 | 1.3 | 1.84666 / 23.8 | element 14 |
| 24 | 51.4225 | 2.8 | air |  |
| 25 | -89.2197 | 3.2 | 1.80518 / 25.4 | element 15 |
| 26 | -26.3728 | 1.3 | 1.744 / 44.8 | element 16 |
| 27 | 162.3606 | 4.1 | air |  |
| 28 | infinity | 27.3128 | air | stop |
| 29 | 57.0723 | 4.1 | 1.48749 / 70.5 | element 17 |
| 30 | -47.3394 | 0.8 | air |  |
| 31 | 135.0079 | 7.6 | 1.51742 / 52.3 | element 18 |
| 32 | -31.0619 | 1.7 | 1.80518 / 25.4 | element 19 |
| 33 | -114.3448 | 6.7527 | air |  |
| 34 | -46.0933 | 1.3 | 1.816 / 46.6 | element 20 |
| 35 | 31.0312 | 4.4 | 1.7552 / 27.5 | element 21 |
| 36 | -181.0133 | 53.875712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.7255E-06 | 2.4724E-10 | 7.1737E-13 | -1.7822E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 53.8135 | mm | 0.215 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
