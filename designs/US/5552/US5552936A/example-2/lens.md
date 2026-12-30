# Zoom lens, 2 elements, 28.84 to 42 mm

- lens: US5552936A/example-2
- source: US5552936A
- example: Example 2 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.84 to 42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Two-unit zoom lens". It has 2 elements
and 4 aspheric surfaces. The focal length is 28.84 to 42 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses k for 1 + K; its k is reduced by 1 here. As printed k = 0.01 to 1.35 for the main
  surface, the light is sharp only this way.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d4 |
|---|---|---|---|
| 1 | 28.84 | 9.3 | 30.84 |
| 2 | 42 | 1.5 | 37.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -124.1687 | 1.5 | 1.49244 / 57.6 | element 1, asphere |
| 2 | 21.4086 | d2 | air | asphere |
| 3 | 5.1707 | 3 | 1.49244 / 57.6 | element 2, asphere |
| 4 | 9.1068 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 176.95278 | 2.756456E-04 | -2.92709E-06 | 1.24819E-08 |
| 2 | -27.94468 | 6.23202E-04 | -4.75034E-06 | -6.26095E-10 |
| 3 | -0.9882692 | 1.036058E-03 | 1.21024E-04 | -3.03968E-06 |
| 4 | 6.6914645 | 4.715E-04 | 1.47725E-04 | 1.63473E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 30.84 | mm | 0.05 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.76 | mm | 0.05 | printed | Example 2 in text.md |
| element_1 | focal length of element 1 |  | -36.96 | mm | 0.148 | printed | text.md |
| element_2 | focal length of element 2 |  | 19.41 | mm | 0.0776 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved: its radius is -125 mm.
- The diaphragm moves with the second lens; the text does not say where it stands.
- The aspheric table prints 10^6 as the power of a3 of R3; the other two examples have 10^-6, which
  is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
