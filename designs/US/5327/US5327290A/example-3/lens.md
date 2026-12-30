# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9

- lens: US5327290A/example-3
- source: US5327290A
- example: Example 3 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 5 elements and 5 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 7.9. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by ε = 1 + K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 9.204 | 7.724572 |
| 2 | 58.5 | 5.3 | 4.907 | 22.00692 |
| 3 | 86.6 | 7.9 | 2.04 | 42.98713 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.47 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | -370.939 | 0.95 | air |  |
| 3 | -18.934 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -44.051 | 4.675 | air | asphere |
| 5 | -572.21 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -14.294 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -27.893 | 4 | 1.75 / 25.14 | element 4, asphere |
| 9 | -29.1 | 6 | air |  |
| 10 | -10.986 | 1.044 | 1.7545 / 51.57 | element 5, asphere |
| 11 | -39.051 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | -1.2226E-05 | -1.0475E-08 | 4.9965E-11 | 0 | 0 |
| 4 | 0 | 2.1838E-07 | 2.0884E-08 | 5.7958E-11 | 0 | 0 |
| 6 | -1 | 3.65E-05 | 5.8936E-08 | -4.8977E-10 | -1.4097E-11 | 2.0479E-13 |
| 8 | 0 | 5.0828E-05 | 3.0784E-07 | -1.3168E-09 | -4.0828E-11 | 4.6214E-13 |
| 10 | 0 | 1.0283E-05 | 1.2446E-07 | -4.8134E-09 | 7.8053E-11 | 1.6921E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
