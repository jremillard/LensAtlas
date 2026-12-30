# Compact zoom lens for 35 mm film, f = 26.05 to 49.61 mm

- lens: US5270861A/example-1
- source: US5270861A
- example: Example 1, Table 1
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.05 to 49.61
- f_number: 8.2 to 11.24
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small 35 mm camera with only three lenses, two of plastic with aspheric
surfaces. The positive front group carries the stop inside, the negative rear lens moves separately.
Closer groups give the longer focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), calculated from the glass code. The Abbe number is
  at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | A |
|---|---|---|---|
| 1 | 49.61 | 11.24 | 6.51 |
| 2 | 34.63 | 9.4 | 9.37 |
| 3 | 26.05 | 8.2 | 12.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -173.69 | 1.4 | 1.59452 / 30.9 | 590309 |
| 2 | 23.2558139535 | 1.3 | air | asphere |
| 3 | infinity | 2.12 | air | stop |
| 4 | 60.11 | 3.6 | 1.49403 / 57.4 | 492574 |
| 5 | -7.1428571429 | A | air | asphere |
| 6 | -10.6382978723 | 2 | 1.53812 / 40.5 | 535405, asphere |
| 7 | 1334.15 | 35.53371 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.54E-04 | -8.78E-05 | 4.47E-05 | -8.43E-06 | 5.74E-07 | 0 |
| 5 | -0.989 | -1.04E-04 | -6.91E-05 | 1.16E-05 | -1.05E-06 | 4.68E-08 | -8.06E-10 |
| 6 | -0.705 | -2.97E-05 | -3.43E-06 | 1.25E-07 | -3.07E-09 | 3.98E-11 | -2.22E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.61 | mm | 1.6 | printed | Table 1, EF |
| f_2 | focal length | position 2 | 34.63 | mm | 0.8 | printed | Table 1, EF |
| f_3 | focal length | position 3 | 26.05 | mm | 0.4 | printed | Table 1, EF |
| front_f | focal length of surfaces 1 to 5 |  | 16.83 | mm | 0.101 | printed | Table 1 |
| front_bf | back focus of the front group alone |  | 19.39 | mm | 0.12 | printed | Table 1 |
| rear_f | focal length of surfaces 6 to 7 |  | -19.48 | mm | 0.15 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the glasses as six-digit codes, for example 590309 for 1.590 and 30.9. The
  remarks have the codes. The focal lengths follow with the indexes of the e line, which are
  calculated here from the code. With the d line they are 0.3 to 0.5 percent longer, except for the
  longest one of example 1.
- The curvatures of the aspheric surfaces are printed with two or three digits only (0.043, -0.140,
  -0.094). So the focal lengths can differ by up to 3 percent at the long end: the last digit of
  -0.094 alone changes the focal length of the rear group by 0.5 percent. The trace gives 48.31,
  34.03 and 25.73.
- Field: the text says that the lens is for a 35 mm camera. 21.6 mm is half the diagonal of its
  picture of 24 x 36 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
