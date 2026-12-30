# Zoom lens, 11 elements, 4.25 to 50.14 mm, f/1.65 to 2.35

- lens: US6606200B1/example-10
- source: US6606200B1
- example: Numerical example 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 50.14
- f_number: 1.65 to 2.35
- half_field_deg: 29.45 to 2.74
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 11 elements with 2 aspheric surfaces. The focal length is 4.25 to
50.14 mm at f/1.65 to 2.35, with a half field of 29.45 to 2.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... in mm at the design
  wavelength, taken as the d line (587.6 nm), first order. At another wavelength λ the path is φ λ /
  0.5876. A negative C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is
  the power of r.

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.25 | 1.65 | 29.45 | 0.68 | 17.23 | 8.93 | 2.983634 |
| 2 | 13.67 | not given | not given | 10.3 | 7.61 | 5.86 | 6.044247 |
| 3 | 50.14 | 2.35 | 2.74 | 16.71 | 1.2 | 8.93 | 2.989054 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.264 | 1 | 1.85504 / 23.8 |  |
| 2 | 17.959 | 4.7 | 1.60548 / 60.6 |  |
| 3 | 242.518 | 0.17 | air |  |
| 4 | 20.903 | 2.7 | 1.69979 / 55.5 |  |
| 5 | 75.589 | d5 | air |  |
| 6 | 37.611 | 0.65 | 1.88815 / 40.8 |  |
| 7 | 5.444 | 2.32 | air |  |
| 8 | -16.985 | 0.6 | 1.88815 / 40.8 |  |
| 9 | 34.204 | 0.45 | air |  |
| 10 | 10.819 | 2.45 | 1.85504 / 23.8 |  |
| 11 | -15.058 | 0.22 | air |  |
| 12 | -10.736 | 0.6 | 1.77621 / 49.6 |  |
| 13 | 29.571 | d13 | air |  |
| 14 | infinity | 2.8 | air | stop |
| 15 | -8.983 | 0.9 | 1.60548 / 60.7 |  |
| 16 | -19.732 | 0.2 | air |  |
| 17 | 44.67 | 2.9 | 1.58547 / 59.4 |  |
| 18 | -12.686 | d18 | air | asphere |
| 19 | 12.589 | 0.8 | 1.85504 / 23.8 | asphere |
| 20 | 7.406 | 4.7 | 1.59143 / 61.2 |  |
| 21 | -25.218 | 1.5 | air | diffractive |
| 22 | infinity | 17.54 | 1.51825 / 64.1 | filter or cover glass |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 1.50831 | 1.57643E-04 | 1.32509E-06 | 2.89054E-08 |
| 19 | -0.876559 | 4.01143E-05 | 5.66013E-07 | 3E-09 |

| surface | C2 | C4 |
|---|---|---|
| 21 | -3.78392E-04 | 1.79373E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 13.67 | mm | 0.0547 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 50.14 | mm | 0.201 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are those of the e line (546.1 nm): 1.85504, 1.60548 and 1.51825 are the e line values
  of glasses that the other examples print with 1.84666, 1.60311 and 1.51633.
- Both terms of the diffractive surface 21 are given with the opposite sign: the patent prints C1 =
  +3.78392E-04 and C2 = -1.79373E-05. With C1 = -3.78392E-04 the three focal lengths are right
  within 0.11 percent, with the plus sign they are 2.4 to 2.9 percent too long. With C2 turned round
  as well the light on the axis comes together 60 times better at the wide end.
- The word "stop" stands in the row of surface 11 of the text, but surface 14 has the radius 0,
  which the other examples use for the stop. Surface 14 is given.
- The table of spaces calls them d6, d14 and d19: they are 5, 13 and 18 of the lens table.
- The table was read by an AI from the text of the patent and traced before it was taken.
