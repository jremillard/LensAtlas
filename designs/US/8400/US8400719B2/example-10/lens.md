# Camera lens, 9 elements, 14.42 mm, f/1.76

- lens: US8400719B2/example-10
- source: US8400719B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.42
- f_number: 1.76
- half_field_deg: 37.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and one aspheric surface. The focal length is 14.42 mm at
f/1.76, with a half field of 37.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5518 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.5782 | 3.2887 | 1.87384 / 27 | element 1 |
| 2 | 71.8987 | 0.2 | air |  |
| 3 | 55.9274 | 1 | 1.51788 / 70.1 | element 2 |
| 4 | 15.4795 | 17.1461 | air |  |
| 5 | infinity | 4.07 | air | stop |
| 6 | -8.1708 | 0.7 | 1.74472 / 27.1 | element 3 |
| 7 | 24.9435 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 24.9435 | 3.4466 | 1.883 / 40.8 | element 5 |
| 9 | -13.3338 | 0.2 | air |  |
| 10 | 17.9421 | 3.9772 | 1.883 / 40.8 | element 6 |
| 11 | -23.8031 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -23.8031 | 0.7 | 1.6319 / 34.2 | element 8 |
| 13 | 15.6242 | 1.4078 | air |  |
| 14 | 23.3948 | 2.6189 | 1.68863 / 52.9 | element 9 |
| 15 | -43.8145 | 16.22604 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1 | 1.1057E-04 | -6.27408E-08 | 5.37876E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4199 | mm | 0.0577 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.22601 | mm | 0.0649 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5518 deg | 9.8 | mm | 0.196 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
