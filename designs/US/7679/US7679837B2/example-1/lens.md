# Zoom lens, 15 elements, 4.801 to 115.032 mm, f/2.88 to 4.42

- lens: US7679837B2/example-1
- source: US7679837B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.801 to 115.032
- f_number: 2.88 to 4.42
- half_field_deg: 38.39 to 1.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, image pickup device,
and digital apparatus". It has 15 elements and 5 aspheric surfaces. The focal length is 4.801 to
115.032 mm at f/2.88 to 4.42, with a half field of 38.39 to 1.74 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.801 | 2.88 | 38.3945 | 0.7 | 24.421 | 2.839 | 2.2 | 0.607314 |
| 2 | 23.517 | 4.013 | 8.541 | 20.491 | 3.905 | 21.513 | 11.4 | 0.607325 |
| 3 | 115.032 | 4.422 | 1.7415 | 52.706 | 2 | 22.431 | 2.736 | 0.618883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.885 | 1.6 | 1.883 / 40.8 | element 1 |
| 2 | 40.775 | 6.145 | 1.48749 / 70.5 | element 2 |
| 3 | -339.265 | 0.116 | air |  |
| 4 | 40.149 | 5.101 | 1.497 / 81.6 | element 3 |
| 5 | 1012.77 | d5 | air |  |
| 6 | 44.169 | 1 | 1.92286 / 20.9 | element 4 |
| 7 | 10.644 | 2.881 | air |  |
| 8 | 31.886 | 1 | 1.81359 / 25.7 | element 5 |
| 9 | 15.317 | 4.14 | air |  |
| 10 | -15.53 | 0.958 | 1.58913 / 61.2 | element 6 |
| 11 | 11.698 | 3.933 | 1.84666 / 23.8 | element 7 |
| 12 | -20.461 | 1.937 | air |  |
| 13 | -10.109 | 0.8 | 1.62041 / 60.4 | element 8 |
| 14 | -44.781 | d14 | air |  |
| 15 | infinity | 1.3 | air | stop |
| 16 | 8.871 | 5.461 | 1.58913 / 61.2 | element 9, asphere |
| 17 | -84.116 | 0.1 | air |  |
| 18 | 21.647 | 3.855 | 1.497 / 81.6 | element 10 |
| 19 | -8.074 | 1.724 | 1.90366 / 31.3 | element 11 |
| 20 | -96.076 | 3.017 | air |  |
| 21 | 21.691 | 1.006 | 1.53048 / 55.7 | element 12, asphere |
| 22 | 16.669 | d22 | air | asphere |
| 23 | 24.33 | 2.363 | 1.5168 / 64.2 | element 13 |
| 24 | -14.68 | 1 | 1.92286 / 20.9 | element 14 |
| 25 | -20.026 | d25 | air |  |
| 26 | -11.691 | 3.24 | 1.6028 / 28.3 | element 15, asphere |
| 27 | -13.135 | 0.638 | air | asphere |
| 28 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.1 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -4.372E-05 | 2.4344E-07 | -8.2591E-09 | 1.7966E-10 |
| 21 | 0 | -1.3146E-03 | -2.1307E-05 | -2.4625E-07 | 1.3891E-08 |
| 22 | 0 | -9.4885E-04 | -1.8721E-05 | 2.7312E-07 | 9.7397E-09 |
| 26 | 0 | 4.3938E-04 | 2.1699E-05 | -2.1102E-06 | 4.4565E-08 |
| 27 | 0 | 1.4909E-03 | -3.2757E-05 | -5.8581E-07 | 1.7089E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.801 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.606 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.3945 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.517 | mm | 0.0941 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.604 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 115.032 | mm | 0.46 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.616 | mm | 0.0575 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 3.52261). The patent means something else, or the number was misread.
