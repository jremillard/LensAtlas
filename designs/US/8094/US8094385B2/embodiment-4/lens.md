# Camera lens, 8 elements, 51.55 mm, f/1.23

- lens: US8094385B2/embodiment-4
- source: US8094385B2
- example: Embodiment 4, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.55
- f_number: 1.23
- half_field_deg: 23.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Image pickup lens and image pickup apparatus". It
has 8 elements and one aspheric surface. The focal length is 51.55 mm at f/1.23, with a half field
of 23.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.02 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -168.156 | 2 | 1.64769 / 33.84 | element 1 |
| 2 | 55.457 | 11.323 | air |  |
| 3 | 70.194 | 9.854 | 1.83481 / 42.72 | element 2 |
| 4 | -155.942 | 11.684 | air |  |
| 5 | 54.017 | 5.077 | 1.8042 / 46.5 | element 3 |
| 6 | 123.828 | 0.2 | air |  |
| 7 | 36.017 | 5.245 | 1.83481 / 42.72 | element 4 |
| 8 | 56.786 | 3.97 | air |  |
| 9 | 90.783 | 1.9 | 1.6727 / 32.17 | element 5 |
| 10 | 24.235 | 8.108 | air |  |
| 11 | infinity | 6.917 | air | stop |
| 12 | -26.06 | 1.8 | 1.74077 / 27.76 | element 6 |
| 13 | 37.821 | 11.282 | 1.8042 / 46.5 | element 7 |
| 14 | -44.517 | 0.2 | air |  |
| 15 | 112.316 | 6 | 1.8061 / 40.73 | element 8 |
| 16 | -60.026 | 32.6 | air | asphere |
| 17 | infinity | 2 | 1.5168 / 64.2 |  |
| 18 | infinity | 3.061871 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 2.45088E-06 | -6.92726E-10 | 2.02333E-12 | -1.22132E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.55 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
