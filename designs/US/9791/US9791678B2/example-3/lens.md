# Camera lens, 13 elements, 18.5 mm, f/4.1

- lens: US9791678B2/example-3
- source: US9791678B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 4.1
- half_field_deg: 39.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 13 elements and 2 aspheric surfaces. The focal length is 18.5
mm at f/4.1, with a half field of 39.11 degrees.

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
- Half field: 39.11 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.1301 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 34.4788 | 4 | 1.755 / 52.29 | element 2 |
| 3 | -1592.1864 | 2.27464 | air |  |
| 4 | 130.1252 | 1 | 1.816 / 46.63 | element 3 |
| 5 | 11.593 | 3 | air | asphere |
| 6 | -40.3914 | 1 | 1.816 / 46.63 | element 4 |
| 7 | 17.5015 | 0.5 | air |  |
| 8 | 14.9985 | 3 | 1.85026 / 32.35 | element 5 |
| 9 | -19.3436 | 0.2 | air |  |
| 10 | -21.6269 | 1 | 1.755 / 52.29 | element 6 |
| 11 | 42.891 | 10.81496 | air |  |
| 12 | infinity | 0.528 | air | stop |
| 13 | 13.7052 | 2 | 1.5168 / 64.12 | element 7 |
| 14 | 132.6864 | 0.066 | air |  |
| 15 | 12.2707 | 3 | 1.49782 / 82.56 | element 8 |
| 16 | -22.2725 | 1 | 1.85026 / 32.35 | element 9 |
| 17 | 35.8394 | 3.26792 | air |  |
| 18 | -84.5308 | 2 | 1.755 / 52.29 | element 10 |
| 19 | -19.7674 | 1 | 1.51823 / 58.89 | element 11 |
| 20 | -45.5513 | 0.1 | air |  |
| 21 | 13.3653 | 2 | 1.5168 / 64.12 | element 12 |
| 22 | 28.4375 | 1 | air |  |
| 23 | 60 | 1 | 1.5168 / 64.12 | element 13, asphere |
| 24 | 22.2132 | 26.253242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.6824 | 7.4541E-05 | 7.51234E-07 | -1.55086E-08 | 5.32599E-10 |
| 23 | -194.6 | -1.37031E-04 | -4.64625E-06 | 5.56028E-08 | -5.34034E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 26.25337 | mm | 0.105 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.11 deg | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 13.1394). The patent means something else, or the number was misread.
