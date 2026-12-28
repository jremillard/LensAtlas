# Camera lens, 9 elements, 1 mm, f/2.08

- lens: US9110231B2/embodiment-2
- source: US9110231B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.08
- half_field_deg: 43.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 mm at f/2.08, with a half field of 43.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.712 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8829 | 0.0601 | 1.48749 / 70.4 | element 1 |
| 2 | 0.5475 | 0.4304 | air |  |
| 3 | -3.7039 | 0.0515 | 1.658 / 36.9 | element 2, asphere |
| 4 | 1.9609 | 0.0384 | air |  |
| 5 | 1.2257 | 0.1432 | 2.001 / 29.1 | element 3 |
| 6 | -3.9627 | 0.0793 | air |  |
| 7 | -1.6672 | 0.0515 | 1.72825 / 28.3 | element 4 |
| 8 | 0.6622 | 0.2377 | 1.8042 / 46.5 | element 5 |
| 9 | -1.1806 | 0.0644 | air |  |
| 10 | infinity | 0.3081 | air | stop |
| 11 | -0.9781 | 0.0473 | 1.88661 / 35 | element 6, asphere |
| 12 | -8.7333 | 0.0563 | air |  |
| 13 | -1.6107 | 0.1066 | 1.8042 / 46.5 | element 7 |
| 14 | -0.7618 | 0.0043 | air |  |
| 15 | -4.4853 | 0.2577 | 1.72916 / 54.7 | element 8 |
| 16 | -0.6764 | 0.0644 | air |  |
| 17 | -1.948 | 0.0515 | 1.75211 / 25 | element 9 |
| 18 | 7.9207 | 1.037749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.45288E-01 | -2.74546E-02 | -2.30199E+00 | 6.56186E+00 | -2.75505E+01 |
| 11 | 0 | -1.45027E+00 | 1.6949E-01 | -5.62269E+01 | 3.35282E+02 | -1.59966E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0002 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.03774 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.712 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
