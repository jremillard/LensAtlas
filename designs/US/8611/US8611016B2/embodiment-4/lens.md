# Zoom lens, 17 elements, 18.54 mm, f/3.61

- lens: US8611016B2/embodiment-4
- source: US8611016B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.54
- f_number: 3.61
- half_field_deg: 33.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 17 elements and 8 aspheric surfaces. The focal length is 18.54
mm at f/3.61, with a half field of 33.47 degrees.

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
- Half field: 33.4658 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.6673 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 51.5703 | 8.083 | 1.497 / 81.6 | element 2 |
| 3 | -254.9346 | 0.15 | air |  |
| 4 | 46.4096 | 4.7384 | 1.618 / 63.4 | element 3 |
| 5 | 147.9449 | 1.987 | air |  |
| 6 | -61.7406 | 0.1659 | 1.5134 / 52.9 | element 4, asphere |
| 7 | -67.2354 | 1.05 | 1.883 / 40.8 | element 5 |
| 8 | 15.0838 | 3.7904 | air |  |
| 9 | -28.2055 | 0.8 | 1.72916 / 54.7 | element 6 |
| 10 | 52.8949 | 0.15 | air |  |
| 11 | 31.9153 | 2.2378 | 1.94595 / 18 | element 7 |
| 12 | -283.7147 | 38.9682 | air |  |
| 13 | 17.0228 | 4.1305 | 1.68893 / 31.1 | element 8, asphere |
| 14 | -191.7447 | 1.6203 | air | asphere |
| 15 | 93.5108 | 0.8 | 1.85014 / 30.1 | element 9 |
| 16 | 11.5939 | 4.4282 | 1.497 / 81.6 | element 10 |
| 17 | -197.2418 | 1.5 | air |  |
| 18 | infinity | 3.5 | air | stop |
| 19 | 30.5018 | 3.3249 | 1.55332 / 71.7 | element 11, asphere |
| 20 | -22.2206 | 0.6 | 1.80518 / 25.5 | element 12 |
| 21 | -35.7434 | 3.1991 | air |  |
| 22 | 20.9432 | 0.6 | 1.83481 / 42.7 | element 13 |
| 23 | 11.5022 | 2.3805 | air |  |
| 24 | -17.4817 | 0.6 | 1.8042 / 46.5 | element 14 |
| 25 | 67.9406 | 2.0703 | 1.78472 / 25.7 | element 15 |
| 26 | -61.0368 | 0.15 | air |  |
| 27 | 32.8552 | 2.7436 | 1.5311 / 56 | element 16, asphere |
| 28 | -60.7464 | 28.4076 | air | asphere |
| 29 | 20.2602 | 4.6481 | 1.5067 / 70.5 | element 17, asphere |
| 30 | 85.3546 | 15.853755 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.18078E-05 | -3.1317E-08 | -6.88758E-10 | 4.10811E-12 | 1.05938E-24 | -2.47656E-28 |
| 13 | 0 | -1.01072E-05 | 6.12657E-09 | 0 | 0 | 0 | 0 |
| 14 | 0 | 1.0911E-05 | 1.19433E-08 | 0 | 0 | 0 | 0 |
| 19 | 0 | -1.02373E-05 | 2.38152E-08 | -5.10196E-10 | 6.20653E-12 | 0 | 0 |
| 27 | 0 | 4.15374E-05 | 2.80506E-08 | 0 | 0 | 0 | 0 |
| 28 | 0 | 1.67525E-05 | 1.54487E-07 | 0 | 0 | 0 | 0 |
| 29 | 0 | 3.95211E-06 | -4.51318E-09 | 0 | 0 | 0 | 0 |
| 30 | 0 | 2.86326E-05 | -4.15745E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5399 | mm | 0.0742 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.24 | mm | 0.065 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 33.4658 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 15.8538). The
  patent means something else, or the number was misread.
- The space after surface 5, 12, 17, 21, 28 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
