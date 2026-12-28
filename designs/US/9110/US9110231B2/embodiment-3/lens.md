# Camera lens, 12 elements, 1 mm, f/1.46

- lens: US9110231B2/embodiment-3
- source: US9110231B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.46
- half_field_deg: 43.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 12 elements and 3 aspheric
surfaces. The focal length is 1 mm at f/1.46, with a half field of 43.68 degrees.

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
- Half field: 43.6782 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.056 | 0.0687 | 1.58913 / 61.3 | element 1 |
| 2 | 0.7369 | 0.6922 | air |  |
| 3 | -1.6976 | 0.0516 | 1.64769 / 33.8 | element 2 |
| 4 | 6.0142 | 0.2088 | 2.001 / 29.1 | element 3 |
| 5 | -1.4828 | 0.0198 | air |  |
| 6 | -1.3085 | 0.0516 | 1.59551 / 39.2 | element 4 |
| 7 | 6.582 | 0.0043 | air |  |
| 8 | 1.3845 | 0.3124 | 1.83481 / 42.7 | element 5 |
| 9 | -1.2822 | 0.043 | 1.75211 / 25 | element 6 |
| 10 | 0.9947 | 0.2127 | 2.001 / 29.1 | element 7 |
| 11 | 50.1627 | 0.1222 | air |  |
| 12 | infinity | 0.0859 | air | stop |
| 13 | 3.188 | 0.0722 | 1.83481 / 42.7 | element 8 |
| 14 | 140.5228 | 0.2835 | air |  |
| 15 | -1.0745 | 0.0387 | 1.82115 / 24.1 | element 9, asphere |
| 16 | -3.6069 | 0.0243 | air |  |
| 17 | 16.2794 | 0.275 | 1.7725 / 49.6 | element 10 |
| 18 | -0.7267 | 0.0429 | air |  |
| 19 | -1.2452 | 0.4444 | 1.84666 / 23.8 | element 11 |
| 20 | -1.4448 | 0.1151 | air |  |
| 21 | -1.6369 | 0.043 | 1.82115 / 24.1 | element 12, asphere |
| 22 | -6.145 | 0.481829 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | -8.91809E-01 | 1.27191E+00 | -3.32429E+01 | 1.80817E+02 | -5.18316E+02 |
| 21 | 0 | -1.60275E+00 | 6.36984E+00 | -2.08901E+01 | 3.46768E+01 | -2.69215E+01 |
| 22 | 0 | -1.44294E+00 | 5.52201E+00 | -1.57181E+01 | 2.30984E+01 | -1.41666E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0001 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.48182 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.6782 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
