# Zoom lens, 8 elements, 5.04 to 35.5 mm, f/1.85 to 2.94

- lens: US6606200B1/example-5
- source: US6606200B1
- example: Numerical example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.04 to 35.5
- f_number: 1.85 to 2.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 8 elements with 2 aspheric surfaces. The focal length is 5.04 to
35.5 mm at f/1.85 to 2.94. The table gives 2 positions.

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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 1.85 | not given | 2.275 | 12.884 | 3.791 | 2.824293 |
| 2 | 35.5 | 2.94 | not given | 13.422 | 1.737 | 5.317 | 1.220351 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.37473 | 0.7 | 1.84666 / 23.8 |  |
| 2 | 19.55279 | 4.31011 | 1.6968 / 55.5 |  |
| 3 | -54.32426 | 0.17 | air |  |
| 4 | 13.17499 | 2.69132 | 1.713 / 53.9 |  |
| 5 | 20.67382 | d5 | air |  |
| 6 | -14.88664 | 0.5 | 1.83481 / 42.7 | diffractive |
| 7 | 7.50001 | d7 | air | diffractive |
| 8 | infinity | 1 | air | stop |
| 9 | 5.56943 | 3.1 | 1.58313 / 59.4 | asphere |
| 10 | -11.97409 | 0.07509 | air |  |
| 11 | 7.4594 | 0.55 | 1.84666 / 23.8 |  |
| 12 | 4.29317 | d12 | air |  |
| 13 | 12.1038 | 3 | 1.58313 / 59.4 | asphere |
| 14 | -5.81407 | 0.5 | 1.84666 / 23.8 |  |
| 15 | -10.11419 | 0.75 | air |  |
| 16 | infinity | 3.2684 | 1.51633 / 64.1 | filter or cover glass |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.87057 | 9.4139E-06 | 6.26194E-06 | -1.65777E-06 | 5.82872E-08 |
| 13 | 7.18471 | 6.84831E-05 | -1.700558E-05 | 0 | -1.7821E-06 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 6 | -2.9837E-04 | 3.7119E-04 | 1.6427E-05 |
| 7 | 1.1128E-02 | -9.8388E-04 | -3.1534E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 35.5 | mm | 0.142 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the focal lengths and F-numbers of the two ends, the text of the table the
  spaces. The field is not printed.
- The list of surface 13 prints A2, A3 and A5, no A4.
- The table was read by an AI from the text of the patent and traced before it was taken.
