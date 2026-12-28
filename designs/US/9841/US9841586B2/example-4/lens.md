# Camera lens, 8 elements, 25.878 mm, f/1.76

- lens: US9841586B2/example-4
- source: US9841586B2
- example: Numerical Example 4, TABLE-US-00022 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.878
- f_number: 1.76
- half_field_deg: 23.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus, and camera system". It has 8 elements and 4
aspheric surfaces. The focal length is 25.878 mm at f/1.76, with a half field of 23.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6324 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8785 | 4.3 | 2.00069 / 25.5 | element 1 |
| 2 | 127.8616 | 1.5265 | air |  |
| 3 | 183.8699 | 0.7 | 1.51742 / 52.1 | element 2 |
| 4 | 10.0557 | 7.3268 | air |  |
| 5 | -14.1493 | 2.77 | 1.75211 / 25 | element 3 |
| 6 | 22.4277 | 5.15 | 1.72916 / 54.7 | element 4 |
| 7 | -18.52 | 0.6 | air |  |
| 8 | infinity | 1.7 | air | stop |
| 9 | 36.688 | 5.5 | 1.8042 / 46.5 | element 5 |
| 10 | -51.7984 | 2.35 | air |  |
| 11 | 253.2104 | 2.5 | 1.5338 / 55.6 | element 6, asphere |
| 12 | 22.1105 | 9.5295 | air | asphere |
| 13 | 31.3591 | 6.5 | 1.5338 / 55.6 | element 7, asphere |
| 14 | -20.3491 | 3.5472 | air | asphere |
| 15 | -30.6242 | 1 | 1.58144 / 40.9 | element 8 |
| 16 | -82.3348 | 10.8 | air |  |
| 17 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 1.61276E-05 | -5.81668E-07 | -2.09502E-09 | 7.71341E-10 | -2.108E-11 | 2.38633E-13 | -1.00673E-15 |
| 12 | 0 | 1.81047E-05 | 1.27838E-06 | -1.03829E-07 | 3.56865E-09 | -6.09424E-11 | 5.06181E-13 | -1.58084E-15 |
| 13 | 0 | 1.78062E-05 | 2.01697E-07 | -9.59188E-09 | 2.58013E-10 | -3.40082E-12 | 2.22992E-14 | -5.27487E-17 |
| 14 | 0 | 4.8716E-05 | -1.55628E-07 | 3.63235E-09 | -5.25127E-11 | 9.47811E-13 | -9.91324E-15 | 4.47375E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.8784 | mm | 0.104 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.6324 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
