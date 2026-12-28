# Camera lens, 12 elements, 18.5 mm, f/4.11

- lens: US9791678B2/example-1
- source: US9791678B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 4.11
- half_field_deg: 39.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5
mm at f/4.11, with a half field of 39.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.18 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.9802 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 30.68 | 4 | 1.755 / 52.29 | element 2 |
| 3 | 335.7161 | 1.86981 | air |  |
| 4 | 46.5048 | 1 | 1.816 / 46.63 | element 3 |
| 5 | 9.6609 | 3.5 | air | asphere |
| 6 | -23.7772 | 1 | 1.816 / 46.63 | element 4 |
| 7 | 23.5386 | 0.3 | air |  |
| 8 | 17.5556 | 3.5 | 1.85026 / 32.35 | element 5 |
| 9 | -15.6449 | 1 | 1.755 / 52.29 | element 6 |
| 10 | 228.0043 | 9.61764 | air |  |
| 11 | infinity | 0.528 | air | stop |
| 12 | 15.3232 | 2 | 1.5168 / 64.12 | element 7 |
| 13 | 1154.3277 | 0.066 | air |  |
| 14 | 12.4462 | 3 | 1.49782 / 82.56 | element 8 |
| 15 | -21.9705 | 1 | 1.85026 / 32.35 | element 9 |
| 16 | 39.0608 | 3.59458 | air |  |
| 17 | -18.6716 | 1.6 | 1.51823 / 58.89 | element 10 |
| 18 | -12.8073 | 0.1 | air |  |
| 19 | 12.4847 | 2 | 1.5168 / 64.12 | element 11 |
| 20 | 34.3216 | 0.7 | air |  |
| 21 | 60 | 1 | 1.5168 / 64.12 | element 12, asphere |
| 22 | 17.7163 | 27.115509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.4197 | 6.8136E-05 | 2.12992E-06 | -3.60026E-08 | 8.02177E-10 |
| 21 | -194.9 | -1.53238E-04 | -3.21406E-06 | 8.44333E-09 | 2.91566E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 27.11574 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.18 deg | 14.25 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
