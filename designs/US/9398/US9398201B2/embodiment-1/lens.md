# Zoom lens, 19 elements, 12.48 mm, f/3.64

- lens: US9398201B2/embodiment-1
- source: US9398201B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.48
- f_number: 3.64
- half_field_deg: 44.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 19 elements and 5 aspheric
surfaces. The focal length is 12.48 mm at f/3.64, with a half field of 44.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.1636 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.3521 | 1.8 | 1.69895 / 30 | element 1 |
| 2 | 62.6456 | 6.2009 | 1.437 / 95.1 | element 2 |
| 3 | -397.5192 | 0.2 | air |  |
| 4 | 63.8236 | 3.9427 | 1.59282 / 68.6 | element 3 |
| 5 | 201.7142 | 0.45 | air |  |
| 6 | 96.5126 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 12.4784 | 7.3348 | air |  |
| 8 | -28.0639 | 1 | 1.772 / 50 | element 5, asphere |
| 9 | -98.3131 | 0.2 | air | asphere |
| 10 | 91.9808 | 2.8959 | 1.92286 / 20.9 | element 6 |
| 11 | -32.5014 | 1.7626 | air |  |
| 12 | -17.062 | 0.7 | 1.7725 / 49.6 | element 7 |
| 13 | -38.5066 | 23.9411 | air |  |
| 14 | infinity | 11.8655 | air | stop |
| 15 | 16.7761 | 3.3939 | 1.58144 / 40.9 | element 8 |
| 16 | 5986.5737 | 0.8 | 1.772 / 50 | element 9 |
| 17 | 491.2528 | 1.5585 | air | asphere |
| 18 | 51.8443 | 3.4329 | 1.497 / 81.6 | element 10 |
| 19 | -26.0553 | 0.6552 | air |  |
| 20 | 522.1271 | 0.6091 | 1.90366 / 31.3 | element 11 |
| 21 | 12.8813 | 2.177 | 1.5168 / 64.2 | element 12 |
| 22 | 24.5575 | 0.9031 | air |  |
| 23 | 21.2531 | 5.219 | 1.525 / 70.3 | element 13, asphere |
| 24 | -14.3943 | 0.6 | 1.59551 / 39.2 | element 14 |
| 25 | -31.3774 | 1.2106 | air |  |
| 26 | -634.5972 | 1.7718 | 1.51823 / 59 | element 15 |
| 27 | -29.0653 | 1.9528 | air |  |
| 28 | 51.7367 | 0.6 | 1.55332 / 71.7 | element 16 |
| 29 | 11.8336 | 6.1041 | air | asphere |
| 30 | -15.9728 | 0.6 | 1.7725 / 49.6 | element 17 |
| 31 | -36.8441 | 0.2 | air |  |
| 32 | 112.0332 | 1.3643 | 1.72825 / 28.3 | element 18 |
| 33 | -129.4867 | 0.45 | air |  |
| 34 | -133.4596 | 2.3961 | 1.7495 / 35 | element 19 |
| 35 | -35.0846 | 14.357694 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.51279E-05 | -5.81384E-07 | -1.58186E-10 | 9.96757E-13 |
| 9 | 0 | 2.18841E-05 | -6.64572E-07 | 0 | 0 |
| 17 | 0 | 5.30316E-05 | 2.63684E-08 | 4.12965E-10 | -2.28732E-12 |
| 23 | 0 | -2.98927E-05 | -1.45365E-08 | 0 | 0 |
| 29 | 0 | -2.83493E-05 | 1.25456E-07 | -8.3723E-09 | 8.44871E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.48 | mm | 0.0499 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.508 | mm | 0.058 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 44.1636 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.3577). The
  patent means something else, or the number was misread.
- The space after surface 5, 13, 14, 27, 29, 33 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
