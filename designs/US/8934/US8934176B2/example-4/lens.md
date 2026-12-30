# Wide-angle lens, 10 elements, 6.9 mm, f/3.62

- lens: US8934176B2/example-4
- source: US8934176B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.9
- f_number: 3.62
- half_field_deg: 49.41
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing optical system". It has 10 elements and 3 aspheric surfaces. The focal length is
6.9 mm at f/3.62, with a half field of 49.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.415 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.6582 | 1.8 | 1.76802 / 49.23 | element 1, asphere |
| 2 | 11.1606 | 10.6 | air | conic |
| 3 | -41.8065 | 3.2 | 1.76802 / 49.23 | element 2 |
| 4 | 17.5136 | 3.8 | air | asphere |
| 5 | 14.4408 | 2.3 | 1.92286 / 20.88 | element 3 |
| 6 | 23.094 | 11.9986 | air |  |
| 7 | 13.219 | 1.5 | 1.755 / 52.32 | element 4 |
| 8 | 37.929 | 1.5974 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 21.6826 | 6.5 | 1.49782 / 82.56 | element 5 |
| 11 | -9.3713 | 1 | 1.883 / 40.77 | element 6 |
| 12 | -50.0183 | 1.42 | air |  |
| 13 | 11.9486 | 1.2 | 1.90366 / 31.31 | element 7 |
| 14 | 7.9899 | 2.5 | 1.49782 / 82.56 | element 8 |
| 15 | -409.7597 | 1.25 | air |  |
| 16 | -5817.7134 | 1.8 | 1.49782 / 82.56 | element 9 |
| 17 | -17.31 | 0.4 | air |  |
| 18 | -13.7854 | 1.2 | 1.76802 / 49.23 | element 10 |
| 19 | -21.3255 | 14.6664 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 10.2695 | 6.5208E-08 | 4.5111E-09 | 0 |
| 2 | -1.6591 | 0 | 0 | 0 |
| 4 | 1.738 | 1.5432E-04 | 3.8186E-07 | 0 |
| 19 | -22.6774 | -1.3542E-04 | 5.0739E-06 | -6.228E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.6644 | mm | 0.0587 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.415 deg | 7.962 | mm | 0.159 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height,
  thicknesses.
- **Doubtful value** `ih` (calculated 7.29965): the printed height is that without distortion.
- **Corrected:** the calculated image distance was 14.597902 here. The narrow beam on the axis meets at 14.6664;
  two separate calculations agree on this.
