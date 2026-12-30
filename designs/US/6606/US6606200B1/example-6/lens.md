# Zoom lens, 12 elements, 4.06 to 80.97 mm, f/1.65 to 3.69

- lens: US6606200B1/example-6
- source: US6606200B1
- example: Numerical example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.06 to 80.97
- f_number: 1.65 to 3.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 12 elements with 1 aspheric surface. The focal length is 4.06 to
80.97 mm at f/1.65 to 3.69. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.06 | 1.65 | not given | 0.8 | 27.2 | 2.378 | 10.873 | 3.606988 |
| 2 | 80.97 | 3.69 | not given | 26.8 | 1.2 | 2.503 | 10.748 | 3.508858 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.74034 | 1.2 | 1.84666 / 23.8 |  |
| 2 | 32.1345 | 0.30842 | air |  |
| 3 | 38.82454 | 3.7 | 1.60311 / 60.7 |  |
| 4 | -187.58422 | 0.15 | air |  |
| 5 | 23.57227 | 2.9 | 1.60311 / 60.7 |  |
| 6 | 129.76912 | d6 | air |  |
| 7 | 72.65002 | 0.6 | 1.883 / 40.8 |  |
| 8 | 8.12976 | 2.22916 | air |  |
| 9 | -11.54943 | 0.6 | 1.804 / 46.6 | diffractive |
| 10 | -34.52217 | d10 | air |  |
| 11 | infinity | 1.3 | air | stop |
| 12 | -526.94567 | 2.5 | 1.71999 / 50.2 |  |
| 13 | -20.52361 | 0.2 | air |  |
| 14 | 18.17685 | 4.9 | 1.6968 / 55.5 |  |
| 15 | -11.35273 | 0.7 | 1.84666 / 23.8 |  |
| 16 | -36.46444 | d16 | air |  |
| 17 | -13.94541 | 2 | 1.84666 / 23.8 |  |
| 18 | -7.82927 | 0.6 | 1.60311 / 60.7 |  |
| 19 | 16.78478 | d19 | air |  |
| 20 | 9.14787 | 0.6 | 1.84666 / 23.8 |  |
| 21 | 5.48103 | 6.8 | 1.58313 / 59.4 |  |
| 22 | -14.53224 | 2 | air | asphere |
| 23 | infinity | 3.694 | 1.51633 / 64.1 | filter or cover glass |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -1.26931 | 1.78261E-04 | -3.9171E-06 | 5.31697E-08 | -6.85706E-09 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 9 | 4.9195E-03 | -3.3494E-05 | -2.2608E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.06 | mm | 0.0162 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 80.97 | mm | 0.324 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the focal lengths and F-numbers of the two ends, the text of the table the
  spaces. The field is not printed.
- The first focal length is printed 4.60. The lens gives 4.060, which is also the value of examples
  3 and 8, so 4.06 is given.
- The table was read by an AI from the text of the patent and traced before it was taken.
