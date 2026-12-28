# Zoom lens, 11 elements, 9.192 to 25.233 mm, f/1.48 to 2.94

- lens: US10353184B2/example-1
- source: US10353184B2
- example: Practical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.192 to 25.233
- f_number: 1.48 to 2.94
- half_field_deg: 40.76 to 17.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging apparatus and camera". It has 11 elements and 10 aspheric surfaces. The focal length
is 9.192 to 25.233 mm at f/1.48 to 2.94, with a half field of 40.76 to 17.43 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d9 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1916 | 1.47847 | 40.7594 | 1.0347 | 13.567 | 10.4299 | 1.28 | 8.6539 | 1.008 | 1.384158 |
| 2 | 15.2287 | 2.90252 | 27.462 | 9.2715 | 7.6199 | 4.8803 | 1.06 | 9.3733 | 4.4304 | 1.414977 |
| 3 | 25.2331 | 2.93969 | 17.4304 | 21.2145 | 4.8916 | 1.04 | 1.06 | 12.2839 | 7.4822 | 1.377098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.8854 | 3.2392 | 1.72916 / 54.7 | element 1 |
| 2 | -310.8473 | d2 | air |  |
| 3 | -103.6061 | 1 | 1.805 / 40.9 | element 2, asphere |
| 4 | 16.3301 | d4 | air | asphere |
| 5 | -11.1166 | 0.3 | 1.5168 / 64.2 | element 3 |
| 6 | 157.6776 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 157.6776 | 1.0994 | 2.00272 / 19.3 | element 5 |
| 8 | -40.9944 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 14.7157 | 5.5066 | 1.55332 / 71.5 | element 6, asphere |
| 11 | -22.476 | 1.1 | air | asphere |
| 12 | 12.5524 | 3.6735 | 1.437 / 95.1 | element 7 |
| 13 | -55.9008 | 0.5423 | air |  |
| 14 | -241.9518 | 0.3034 | 1.80518 / 25.5 | element 8 |
| 15 | 10.763 | 1.6995 | air |  |
| 16 | 16.1545 | 1.865 | 1.58575 / 59.5 | element 9, asphere |
| 17 | 65.593 | d17 | air | asphere |
| 18 | 16.8502 | 3.017 | 1.68893 / 31.2 | element 10, asphere |
| 19 | -604.7229 | d19 | air | asphere |
| 20 | 11.4458 | 0.6295 | 1.6355 / 23.9 | element 11, asphere |
| 21 | 7.0709 | 2.2459 | air | asphere |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.77033E-05 | -7.35181E-07 | 3.87064E-09 | -8.52922E-12 | 0 |
| 4 | -0.289966 | 8.45198E-05 | -6.27824E-07 | 1.11137E-09 | 1.09638E-12 | 0 |
| 10 | 0 | -4.40239E-05 | 1.5911E-07 | -3.40443E-09 | 7.92136E-12 | 0 |
| 11 | 0 | 8.46482E-05 | -5.88157E-08 | -2.3739E-09 | 1.05185E-11 | 0 |
| 16 | 0 | 4.71339E-05 | 2.53489E-07 | 8.35339E-09 | 0 | 0 |
| 17 | 0 | 1.77648E-05 | 1.02776E-06 | 1.89649E-08 | 0 | 0 |
| 18 | 0.920138 | -1.02721E-04 | -5.90975E-07 | -1.21339E-08 | 6.2319E-11 | 3.109857E-12 |
| 19 | 48 | -6.65169E-05 | -8.58466E-07 | -3.71722E-09 | 3.38607E-11 | -9.91875E-21 |
| 20 | -11.4235 | -1.78123E-03 | 4.78222E-05 | -6.1235E-07 | 2.80767E-09 | 4.44282E-22 |
| 21 | -3.31984 | -1.86116E-03 | 5.41771E-05 | -7.00773E-07 | 3.03657E-09 | 3.54478E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1916 | mm | 0.0368 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.38409 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7594 deg, position 1 | 6.609 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.2287 | mm | 0.0609 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.41488 | mm | 0.00761 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.462 deg, position 2 | 7.365 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 25.2331 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.37695 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.4304 deg, position 3 | 7.73 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 7.0531), `ih_3` (calculated 5.54047): the printed height
  may be that of the image sensor, or a rounded field angle.
