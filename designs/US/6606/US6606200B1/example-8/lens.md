# Zoom lens, 10 elements, 4.06 to 80.87 mm, f/1.65 to 3.69

- lens: US6606200B1/example-8
- source: US6606200B1
- example: Numerical example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.06 to 80.87
- f_number: 1.65 to 3.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 10 elements with 2 aspheric surfaces. The focal length is 4.06 to
80.87 mm at f/1.65 to 3.69. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... in mm at the design
  wavelength, taken as the d line (587.6 nm), first order. At another wavelength λ the path is φ λ /
  0.5876. A negative C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is
  the power of r.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.06 | 1.65 | not given | 0.9 | 27.2 | 3.88 | 10.87 | 5.060761 |
| 2 | 80.87 | 3.69 | not given | 26.9 | 1.2 | 4 | 10.75 | 4.974603 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.73724 | 1.2 | 1.8467 / 23.78 |  |
| 2 | 32.58878 | 0.510035 | air |  |
| 3 | 37.68191 | 3.7 | 1.6031 / 60.70 |  |
| 4 | -163.94953 | 0.15 | air |  |
| 5 | 22.82522 | 2.9 | 1.6031 / 60.70 |  |
| 6 | 76.9767 | d6 | air |  |
| 7 | 27.83513 | 0.6 | 1.883 / 40.78 |  |
| 8 | 6.33205 | 2.15 | air |  |
| 9 | -9.4685 | 0.6 | 1.804 / 46.58 |  |
| 10 | 31.40292 | 0.85 | air |  |
| 11 | 23.58993 | 1.8 | 1.8467 / 23.78 |  |
| 12 | -53.50305 | d12 | air |  |
| 13 | infinity | 1.3 | air | stop |
| 14 | 19.51254 | 4 | 1.7859 / 44.19 | asphere |
| 15 | -20.62883 | d15 | air | diffractive |
| 16 | -36.019 | 1 | 1.804 / 46.58 |  |
| 17 | 18.53945 | d17 | air |  |
| 18 | 12.69953 | 0.6 | 1.8467 / 23.78 |  |
| 19 | 7.70518 | 6.8 | 1.5831 / 59.38 |  |
| 20 | -12.66926 | 2 | air | asphere |
| 21 | infinity | 3.694 | 1.5163 / 64.15 | filter or cover glass |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -2.061869 | -5.95692E-05 | 4.82231E-07 | -1.96325E-08 | 1.94441E-10 |
| 20 | -1.48354 | 7.25275E-05 | 5.44473E-06 | -3.38139E-07 | 5.44889E-09 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 15 | -2.0903E-03 | 1.1414E-05 | -2.097E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.06 | mm | 0.0162 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 80.87 | mm | 0.323 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the focal lengths and F-numbers of the two ends, the text of the table the
  spaces. The field is not printed.
- Space 15 at the tele end is printed ".00". With 4.00 the sum of spaces 15 and 17 is the same at
  both ends and the focal length is 80.82 (printed 80.87).
- The table was read by an AI from the text of the patent and traced before it was taken.
