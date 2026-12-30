# Zoom lens, 9 elements, 4.19 to 42 mm, f/1.85 to 2.69

- lens: US6606200B1/example-1
- source: US6606200B1
- example: Numerical example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.19 to 42
- f_number: 1.85 to 2.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 9 elements with 2 aspheric surfaces. The focal length is 4.19 to 42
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
| 1 | 4.19 | 1.85 | not given | 0.71 | 11.95 | 6.37 | 5.079876 |
| 2 | 42 | 2.69 | not given | 11.86 | 0.8 | 6.36 | 4.992764 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.72788 | 3 | 1.4875 / 70.81 |  |
| 2 | -89.54359 | 0.17 | air | diffractive |
| 3 | 13.20837 | 1.93 | 1.5687 / 63.16 |  |
| 4 | 28.4002 | d4 | air |  |
| 5 | 26.28312 | 0.5 | 1.8348 / 42.72 |  |
| 6 | 4.21116 | 2.01463 | air |  |
| 7 | -5.63301 | 0.5 | 1.6667 / 48.32 |  |
| 8 | 6.0992 | 1.8 | 1.8467 / 23.78 |  |
| 9 | -59.03524 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 5.2292 | 3.02 | 1.5831 / 59.38 | asphere |
| 12 | -52.47342 | 0.07509 | air |  |
| 13 | 6.84892 | 0.55 | 1.8467 / 23.78 |  |
| 14 | 4.35003 | d14 | air |  |
| 15 | 9.80646 | 2.09 | 1.5831 / 59.38 | asphere |
| 16 | -8.23844 | 0.5 | 1.8467 / 23.78 |  |
| 17 | -16.31366 | 0.75 | air |  |
| 18 | infinity | 3.2684 | 1.5163 / 64.15 | filter or cover glass |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.31427 | 3.39629E-04 | 6.13133E-07 | -2.40623E-09 | -7.60543E-10 |
| 15 | -0.590639 | -6.666E-05 | -6.60839E-06 | 6.15013E-07 | -3.68742E-09 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -1.4509E-03 | 3.2642E-06 | 2.9646E-10 |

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
- The first index is printed 1.8475 with the Abbe number 70.81. With 1.4875, as in example 2, the
  printed focal lengths come out (4.189 and 41.98); with 1.8475 they are 20 percent and far more
  off.
- The table was read by an AI from the text of the patent and traced before it was taken.
