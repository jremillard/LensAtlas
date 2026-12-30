# Zoom lens, 9 elements, 4.19 to 42 mm, f/1.85 to 2.94

- lens: US6606200B1/example-4
- source: US6606200B1
- example: Numerical example 4, in text.md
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.19 | 1.85 | not given | 0.715 | 11.947 | 6.369 | 3.98295 |
| 2 | 42 | 2.94 | not given | 11.862 | 0.8 | 6.387 | 3.882976 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.09031 | 0.7 | 1.84666 / 23.8 |  |
| 2 | 17.82446 | 4.08 | 1.6968 / 55.5 |  |
| 3 | -73.83207 | 0.17 | air |  |
| 4 | 13.73082 | 1.93 | 1.713 / 53.9 |  |
| 5 | 30.99116 | d5 | air |  |
| 6 | 28.23576 | 0.5 | 1.83481 / 42.7 |  |
| 7 | 4.88384 | 2.01463 | air |  |
| 8 | -5.90501 | 0.5 | 1.66672 / 48.3 | diffractive |
| 9 | -17.42349 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 4.96433 | 3.02 | 1.58313 / 59.4 | asphere |
| 12 | -39.74591 | 0.07509 | air |  |
| 13 | 6.45555 | 0.55 | 1.84666 / 23.8 |  |
| 14 | 4.11192 | d14 | air |  |
| 15 | 8.93152 | 2.09 | 1.58313 / 59.4 | asphere |
| 16 | -7.25754 | 0.5 | 1.84666 / 23.8 |  |
| 17 | -14.996 | 0.75 | air |  |
| 18 | infinity | 3.2684 | 1.51633 / 64.1 | filter or cover glass |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.31427 | 3.39629E-04 | 6.13133E-07 | -2.40623E-09 | -7.60542E-10 |
| 15 | -0.590639 | -6.666E-05 | -6.60839E-06 | 6.15013E-07 | -3.68742E-09 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | 9.3192E-03 | -2.3954E-04 | -2.9846E-06 |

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
- Misprint corrected: space 14 at the tele end is printed 3.887. With it the focal length is 39.25
  instead of 42 and the image moves by 2.3 mm. With 6.387 the focal length is 42.03 and the image
  stays, as in examples 1 and 2 (6.36).
- The table was read by an AI from the text of the patent and traced before it was taken.
