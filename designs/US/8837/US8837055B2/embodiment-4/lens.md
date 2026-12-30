# Zoom lens, 17 elements, 18.54 mm, f/3.61

- lens: US8837055B2/embodiment-4
- source: US8837055B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.54
- f_number: 3.61
- half_field_deg: 33.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 17 elements and 8 aspheric surfaces. The focal length is 18.54
mm at f/3.61, with a half field of 33.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.4646 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.3766 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 51.5659 | 8.131 | 1.497 / 81.6 | element 2 |
| 3 | -256.3699 | 0.15 | air |  |
| 4 | 46.5087 | 4.7622 | 1.618 / 63.4 | element 3 |
| 5 | 146.3507 | 1.9601 | air |  |
| 6 | -64.7718 | 0.1984 | 1.5134 / 52.9 | element 4, asphere |
| 7 | -66.8729 | 1.05 | 1.883 / 40.8 | element 5 |
| 8 | 15.0289 | 3.8129 | air |  |
| 9 | -27.5151 | 0.8 | 1.72916 / 54.7 | element 6 |
| 10 | 53.095 | 0.15 | air |  |
| 11 | 32.1292 | 2.2332 | 1.94595 / 18 | element 7 |
| 12 | -264.573 | 38.7428 | air |  |
| 13 | 17.0648 | 4.1381 | 1.68893 / 31.1 | element 8, asphere |
| 14 | -188.8195 | 1.5971 | air | asphere |
| 15 | 94.7672 | 0.8 | 1.85014 / 30.1 | element 9 |
| 16 | 11.65 | 4.4558 | 1.497 / 81.6 | element 10 |
| 17 | -175.5436 | 1.8976 | air |  |
| 18 | infinity | 3.5 | air | stop |
| 19 | 30.6165 | 3.3145 | 1.55332 / 71.7 | element 11, asphere |
| 20 | -22.2505 | 0.6 | 1.80518 / 25.5 | element 12 |
| 21 | -35.7007 | 3.2806 | air |  |
| 22 | 21.0017 | 0.6 | 1.83481 / 42.7 | element 13 |
| 23 | 11.4149 | 2.3678 | air |  |
| 24 | -17.6 | 0.6 | 1.8042 / 46.5 | element 14 |
| 25 | 70.6621 | 2.0669 | 1.78472 / 25.7 | element 15 |
| 26 | -59.2691 | 0.15 | air |  |
| 27 | 32.1103 | 2.7451 | 1.5311 / 56 | element 16, asphere |
| 28 | -66.8568 | 28.1382 | air | asphere |
| 29 | 20.5977 | 4.6937 | 1.5067 / 70.5 | element 17, asphere |
| 30 | 97.0676 | 15.743139 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.10416E-05 | -2.9286E-08 | -6.98171E-10 | 4.08074E-12 | 1.7374E-24 | -2.70044E-28 |
| 13 | 0 | -9.93011E-06 | 5.89524E-09 | 0 | 0 | 0 | 0 |
| 14 | 0 | 1.13075E-05 | 1.02487E-08 | 0 | 0 | 0 | 0 |
| 19 | 0 | -1.01537E-05 | 1.79066E-08 | -3.49077E-10 | 4.2714E-12 | 0 | 0 |
| 27 | 0 | 4.25046E-05 | 2.21671E-08 | 0 | 0 | 0 | 0 |
| 28 | 0 | 1.79639E-05 | 1.43785E-07 | 0 | 0 | 0 | 0 |
| 29 | 0 | 3.72666E-06 | -3.41007E-09 | 0 | 0 | 0 | 0 |
| 30 | 0 | 2.7145E-05 | -4.0567E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5401 | mm | 0.0742 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.13 | mm | 0.0645 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 33.4646 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 15.7431). The
  patent means something else, or the number was misread.
- The space after surface 5, 12, 17, 21, 28 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
