# Zoom lens, 14 elements, 17.51 mm, f/3.61

- lens: US8611016B2/embodiment-1
- source: US8611016B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.51
- f_number: 3.61
- half_field_deg: 35.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 5 aspheric surfaces. The focal length is 17.51
mm at f/3.61, with a half field of 35.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0442 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.4591 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.1058 | 8.2243 | 1.72916 / 54.7 | element 2 |
| 3 | 7500.5295 | 0.1352 | 1.5134 / 52.9 | element 3 |
| 4 | -1133.5148 | 1.1575 | air | asphere |
| 5 | -209.7024 | 0.9 | 1.91082 / 35.2 | element 4 |
| 6 | 12.8687 | 3.6644 | air |  |
| 7 | -26.1078 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 29.7109 | 0.15 | air |  |
| 9 | 23.6979 | 2.1955 | 1.94595 / 18 | element 6 |
| 10 | 542.5245 | 24.2188 | air |  |
| 11 | 14.6021 | 2.8252 | 1.6727 / 32.2 | element 7 |
| 12 | 69.3802 | 0.3586 | air |  |
| 13 | 19.3773 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.1314 | 3.5207 | 1.525 / 70.3 | element 9 |
| 15 | 149.3354 | 1.6851 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 24.579 | 3.0225 | 1.5067 / 70.5 | element 10, asphere |
| 18 | -13.4362 | 0.5 | 1.80518 / 25.5 | element 11 |
| 19 | -20.6145 | 3.1781 | air |  |
| 20 | 29.2848 | 0.6 | 1.83481 / 42.7 | element 12 |
| 21 | 11.7465 | 1.6042 | air |  |
| 22 | -28.7033 | 0.6 | 1.618 / 63.4 | element 13 |
| 23 | 170.9513 | 16.0273 | air |  |
| 24 | 21.3244 | 6.5515 | 1.525 / 70.3 | element 14 |
| 25 | -48.4649 | 14.615339 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.66434E-06 | -6.2508E-10 | -8.58592E-13 | 2.10796E-15 |
| 7 | 0 | 1.23343E-05 | -2.55507E-08 | 0 | 0 |
| 15 | 0 | 5.72394E-05 | 1.91936E-07 | 0 | 0 |
| 17 | 0 | -2.70227E-05 | 8.68997E-08 | 0 | 0 |
| 25 | 0 | 2.87186E-05 | -2.31449E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.51 | mm | 0.07 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 35.0442 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.6153). The
  patent means something else, or the number was misread.
- The space after surface 4, 10, 19, 23 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
