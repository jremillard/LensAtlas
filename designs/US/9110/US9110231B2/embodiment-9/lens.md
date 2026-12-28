# Camera lens, 9 elements, 1 mm, f/2.08

- lens: US9110231B2/embodiment-9
- source: US9110231B2
- example: Embodiment 9, TABLE-US-00033 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.08
- half_field_deg: 42.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 mm at f/2.08, with a half field of 42.85 degrees.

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
- Half field: 42.8528 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7491 | 0.0601 | 1.80139 / 45.4 | element 1 |
| 2 | 0.6546 | 0.3623 | air | asphere |
| 3 | -36.8291 | 0.0515 | 1.58913 / 61.3 | element 2 |
| 4 | 1.0142 | 0.0043 | air |  |
| 5 | 0.9005 | 0.307 | 1.99537 / 28.5 | element 3 |
| 6 | -1.3963 | 0.0515 | 1.97805 / 20.8 | element 4 |
| 7 | 4.2045 | 0.0586 | 1.99537 / 29.1 | element 5 |
| 8 | -29.5201 | 0.3146 | air |  |
| 9 | infinity | 0.2665 | air | stop |
| 10 | -1.4339 | 0.0473 | 1.98775 / 20.7 | element 6, asphere |
| 11 | 13.0135 | 0.0088 | air |  |
| 12 | -18.8711 | 0.3746 | 1.76004 / 48.6 | element 7 |
| 13 | -0.8531 | 0.0043 | air |  |
| 14 | -5.9366 | 0.3026 | 1.78967 / 47.1 | element 8 |
| 15 | -0.8692 | 0.0666 | air |  |
| 16 | 3.7765 | 0.0515 | 1.76108 / 26 | element 9 |
| 17 | 1.3006 | 1.405121 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.55427E-02 | 3.43777E-01 | -4.4557E+00 | 1.55699E+01 | -2.65335E+01 |
| 10 | 0 | -1.32383E+00 | 1.84372E+00 | -6.54946E+01 | 4.24955E+02 | -1.62907E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9999 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.40512 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.8528 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
