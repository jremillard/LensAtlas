# Zoom lens, 9 elements, 4.19 to 42 mm, f/1.85 to 2.94

- lens: US6606200B1/example-7
- source: US6606200B1
- example: Numerical example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.19 to 42
- f_number: 1.85 to 2.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 9 elements with 2 aspheric surfaces. The focal length is 4.19 to 42
mm at f/1.85 to 2.94. The table gives 2 positions.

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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.19 | 1.85 | not given | 0.71 | 11.95 | 6.37 | 4.478033 |
| 2 | 42 | 2.94 | not given | 11.86 | 0.8 | 6.36 | 4.389314 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.70517 | 0.7 | 1.8467 / 23.78 |  |
| 2 | 17.19288 | 4.08 | 1.6968 / 55.53 |  |
| 3 | -102.86764 | 0.17 | air |  |
| 4 | 14.07159 | 1.93 | 1.713 / 53.84 |  |
| 5 | 32.22461 | d5 | air |  |
| 6 | 23.15286 | 0.5 | 1.8348 / 42.72 |  |
| 7 | 4.22374 | 2.01463 | air |  |
| 8 | -5.41469 | 0.5 | 1.6667 / 48.32 |  |
| 9 | 6.03262 | 1.8 | 1.8467 / 23.78 |  |
| 10 | -59.58703 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 4.81561 | 3.02 | 1.5831 / 59.38 | asphere |
| 13 | -104.00046 | 0.07509 | air | diffractive |
| 14 | 5.95904 | 0.55 | 1.8467 / 23.78 |  |
| 15 | 3.81575 | d15 | air |  |
| 16 | 7.32136 | 2 | 1.5163 / 64.15 | asphere |
| 17 | -93.88687 | 0.5 | air |  |
| 18 | infinity | 3.2684 | 1.5163 / 64.15 | filter or cover glass |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.178267 | -6.10271E-04 | -2.70788E-05 | 8.1122E-07 | -5.49452E-08 |
| 16 | -0.421241 | -1.24827E-04 | -5.9839E-05 | 9.41507E-06 | -4.71873E-07 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 13 | -2.4472E-03 | 8.0292E-05 | -2.5459E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the focal lengths and F-numbers of the two ends, the text of the table the
  spaces. The field is not printed.
- The second diffractive term is printed "A2" and read as C2.
- The table was read by an AI from the text of the patent and traced before it was taken.
