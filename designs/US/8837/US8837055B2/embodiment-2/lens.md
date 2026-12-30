# Zoom lens, 14 elements, 18.54 mm, f/3.61

- lens: US8837055B2/embodiment-2
- source: US8837055B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.54
- f_number: 3.61
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 5 aspheric surfaces. The focal length is 18.54
mm at f/3.61.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.6407 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.5193 | 7.9763 | 1.72916 / 54.7 | element 2 |
| 3 | -815.0992 | 0.1336 | 1.5134 / 52.9 | element 3 |
| 4 | -440.4508 | 1.1926 | air | asphere |
| 5 | -129.9191 | 0.9 | 1.91082 / 35.2 | element 4 |
| 6 | 13.7657 | 3.4288 | air |  |
| 7 | -26.2007 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 30.9268 | 0.15 | air |  |
| 9 | 24.7737 | 2.1375 | 1.94595 / 18 | element 6 |
| 10 | 1366.4206 | 24.3053 | air |  |
| 11 | 14.8792 | 2.9134 | 1.6727 / 32.2 | element 7 |
| 12 | 74.1047 | 0.1196 | air |  |
| 13 | 20.1551 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.4277 | 3.6198 | 1.525 / 70.3 | element 9 |
| 15 | 175.1759 | 1.6872 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 25.3358 | 3.1164 | 1.5067 / 70.5 | element 10, asphere |
| 18 | -13.6243 | 0.5 | 1.80518 / 25.5 | element 11 |
| 19 | -20.7221 | 3.1834 | air |  |
| 20 | 27.3159 | 0.6 | 1.83481 / 42.7 | element 12 |
| 21 | 11.6977 | 1.7868 | air |  |
| 22 | -34.8088 | 0.6 | 1.618 / 63.4 | element 13 |
| 23 | 74.3957 | 16.1643 | air |  |
| 24 | 21.668 | 6.2078 | 1.525 / 70.3 | element 14 |
| 25 | -56.9615 | 14.972291 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.7504E-06 | -3.7827E-10 | -2.13675E-12 | 4.12655E-15 |
| 7 | 0 | 1.1195E-05 | -1.53738E-08 | 0 | 0 |
| 15 | 0 | 5.64172E-05 | 1.87513E-07 | 0 | 0 |
| 17 | 0 | -2.72386E-05 | 7.50074E-08 | 0 | 0 |
| 25 | 0 | 2.37053E-05 | -2.00013E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.54 | mm | 0.0742 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.35 | mm | 0.0614 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.9723). The
  patent means something else, or the number was misread.
- The space after surface 4, 10, 19, 23 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
