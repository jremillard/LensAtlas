# Camera lens, 12 elements, 18.5 mm, f/4.14

- lens: US9791678B2/example-2
- source: US9791678B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 4.14
- half_field_deg: 39.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5
mm at f/4.14, with a half field of 39.11 degrees.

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
- Half field: 39.11 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.2359 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 30.6944 | 4.3 | 1.755 / 52.29 | element 2 |
| 3 | 356.9766 | 1.86219 | air |  |
| 4 | 72.4189 | 1 | 1.816 / 46.63 | element 3 |
| 5 | 10.5122 | 3.3 | air | asphere |
| 6 | -43.151 | 1 | 1.816 / 46.63 | element 4 |
| 7 | 19.0384 | 0.5 | air |  |
| 8 | 15.5655 | 3.5 | 1.85026 / 32.35 | element 5 |
| 9 | -17.541 | 1 | 1.755 / 52.29 | element 6 |
| 10 | 51.2872 | 10.30074 | air |  |
| 11 | infinity | 0.528 | air | stop |
| 12 | 13.6167 | 2 | 1.618 / 63.38 | element 7 |
| 13 | 43.7716 | 0.066 | air |  |
| 14 | 12.6174 | 3 | 1.49782 / 82.56 | element 8 |
| 15 | -20.2019 | 1 | 1.85026 / 32.35 | element 9 |
| 16 | 47.9127 | 3.5409 | air |  |
| 17 | -16.8042 | 1.6 | 1.5168 / 64.12 | element 10 |
| 18 | -12.4769 | 0.1 | air |  |
| 19 | 11.3233 | 2 | 1.5168 / 64.12 | element 11 |
| 20 | 34.3216 | 0.6 | air |  |
| 21 | 60 | 1 | 1.58913 / 61.18 | element 12, asphere |
| 22 | 17.6665 | 27.184377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.451 | 6.23785E-05 | 8.93712E-07 | -3.43635E-09 | 1.85114E-10 |
| 21 | -143.7 | -1.88342E-04 | -3.20208E-06 | 4.51585E-08 | -4.69074E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 27.18454 | mm | 0.109 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.11 deg | 14.25 | mm | 0.285 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
