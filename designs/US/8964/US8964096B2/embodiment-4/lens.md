# Camera lens, 8 elements, 51.5 mm, f/1.44

- lens: US8964096B2/embodiment-4
- source: US8964096B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.44
- half_field_deg: 23.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It has 8
elements and 2 aspheric surfaces. The focal length is 51.5 mm at f/1.44, with a half field of 23.21
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.765 | 5.861 | 1.834807 / 42.7 | element 1 |
| 2 | 260.12 | 0.1 | air |  |
| 3 | 25.471 | 4.5 | 1.90366 / 35.5 | element 2 |
| 4 | 39.023 | 1.8 | air |  |
| 5 | 57.837 | 1.6 | 1.761818 / 40.1 | element 3 |
| 6 | 17.263 | 9.774 | air | asphere |
| 7 | infinity | 7.652 | air | stop |
| 8 | -21.469 | 1.8 | 1.84666 / 23.7 | element 4 |
| 9 | 127.101 | 6 | 1.83481 / 42.7 | element 5 |
| 10 | -33.598 | 0.2 | air |  |
| 11 | 891.958 | 4.5 | 1.910822 / 35.2 | element 6 |
| 12 | -76.92 | 0.5 | air | asphere |
| 13 | -131.2 | 5 | 1.910822 / 35.2 | element 7 |
| 14 | -31.165 | 1.5 | 1.786651 / 25.6 | element 8 |
| 15 | -40.607 | 37.805482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.25E-07 | 0 | 0 | 0 |
| 12 | 0 | 2.47E-06 | -2.4E-09 | 1.92E-11 | -4.33E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.8 | mm | 0.151 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
