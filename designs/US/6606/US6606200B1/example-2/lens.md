# Zoom lens, 9 elements, 4.2 to 42 mm, f/1.85 to 2.69

- lens: US6606200B1/example-2
- source: US6606200B1
- example: Numerical example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.2 to 42
- f_number: 1.85 to 2.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 9 elements with 2 aspheric surfaces. The focal length is 4.2 to 42
mm at f/1.85 to 2.69. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2 | 1.85 | not given | 0.76 | 11.95 | 6.37 | 4.999931 |
| 2 | 42 | 2.69 | not given | 11.91 | 0.8 | 6.36 | 4.900354 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.31999 | 3 | 1.4875 / 70.81 |  |
| 2 | -100.19825 | 0.17 | air | diffractive |
| 3 | 13.19629 | 2 | 1.5687 / 63.16 |  |
| 4 | 30.56813 | d4 | air | diffractive |
| 5 | 37.02494 | 0.5 | 1.8348 / 40.72 |  |
| 6 | 4.25213 | 2.274373 | air |  |
| 7 | -5.95437 | 0.5 | 1.5687 / 63.16 |  |
| 8 | 6.40937 | 1.8 | 1.8467 / 23.78 |  |
| 9 | 98.65562 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 5.24683 | 3.02 | 1.5831 / 59.38 | asphere |
| 12 | -50.05577 | 0.07509 | air |  |
| 13 | 6.76376 | 0.55 | 1.8467 / 23.78 |  |
| 14 | 4.32051 | d14 | air |  |
| 15 | 9.55453 | 2.09 | 1.5831 / 59.38 | asphere |
| 16 | -8.482 | 0.5 | 1.8467 / 23.78 |  |
| 17 | -17.47262 | 0.75 | air |  |
| 18 | infinity | 3.2684 | 1.5163 / 64.15 | filter or cover glass |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.31427 | 3.50496E-04 | -1.22406E-06 | 8.39804E-08 | -2.24382E-09 |
| 15 | -0.590639 | -4.69281E-05 | -1.13165E-05 | 1.63721E-06 | -6.84564E-08 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -9.596E-04 | -2.1077E-06 | 1.0417E-08 |
| 4 | -5.5163E-04 | 7.548E-06 | -1.9986E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.0168 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the focal lengths and F-numbers of the two ends, the text of the table the
  spaces. The field is not printed.
- A2 of surface 15 is printed "-0.469281E04" and read as -0.469281E-04.
- The table was read by an AI from the text of the patent and traced before it was taken.
