# Camera lens, 13 elements, 18.5 mm, f/3.35

- lens: US9223119B2/example-1
- source: US9223119B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 3.35
- half_field_deg: 36.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 18.5 mm at f/3.35, with a
half field of 36.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.021 | 1.6 | 1.90366 / 31.3 | element 1 |
| 2 | 16.547 | 0.05 | 1.58306 / 30.2 | element 2 |
| 3 | 15.35 | 8.75 | air | asphere |
| 4 | -767.469 | 1.2 | 1.60311 / 60.6 | element 3 |
| 5 | 39.369 | 0.5 | air |  |
| 6 | 26.962 | 4.5 | 1.84666 / 23.9 | element 4 |
| 7 | 92.015 | 35.92 | air |  |
| 8 | 15.398 | 1.5 | 1.48749 / 70.2 | element 5 |
| 9 | 25.036 | 3.5 | air |  |
| 10 | 30.259 | 2.5 | 1.58313 / 59.4 | element 6, asphere |
| 11 | -384.617 | 1 | air | asphere |
| 12 | 936.559 | 1 | 1.8061 / 33.3 | element 7 |
| 13 | 13.831 | 4.5 | 1.6898 / 62.7 | element 8 |
| 14 | -18.019 | 0.5 | air |  |
| 15 | infinity | 2.6 | air | stop |
| 16 | 47.057 | 2.5 | 1.84666 / 23.9 | element 9 |
| 17 | -20.785 | 1 | 1.86482 / 45.2 | element 10 |
| 18 | 12.673 | 2.09 | air |  |
| 19 | 82.421 | 1.5 | 1.52996 / 55.8 | element 11 |
| 20 | 132.64 | 0.5 | air | asphere |
| 21 | -59.172 | 1 | 1.69198 / 28.2 | element 12 |
| 22 | 14.508 | 3.5 | 1.80052 / 49.3 | element 13 |
| 23 | -71.243 | 0 | air |  |
| 24 | infinity | 20.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.331777 | 2.01452E-06 | 6.77677E-10 | 2.59096E-11 | -2.5375E-13 | 0 |
| 10 | 4.83732 | -1.27633E-04 | -3.56885E-07 | -2.74186E-08 | -3.35246E-11 | 3.75036E-12 |
| 11 | -3278.06 | -1.04354E-05 | -3.24425E-08 | -3.55228E-08 | 2.46465E-10 | 1.36015E-12 |
| 20 | -689.688 | 5.60844E-06 | -4.92965E-07 | -4.03877E-09 | 1.14547E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 20.56 | mm | 0.0822 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.44 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 13.0554): the printed height is that without distortion.
