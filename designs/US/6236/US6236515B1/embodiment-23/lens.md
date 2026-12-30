# Zoom lens for compact cameras, 9 elements, 22.5 to 126 mm, f/5.6 to 10.1

- lens: US6236515B1/embodiment-23
- source: US6236515B1
- example: Embodiment 23, in text.md
- type: zoom lens for compact cameras
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 126
- f_number: 5.6 to 10.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 22.5 to 126 mm at f/5.6 to 10.1. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 in mm at the design wavelength of 587.6 nm, first order. At another wavelength λ the path
  is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 22.5 | 5.6 | 1.2 | 7.531 | 7.419 | 6.998231 |
| 2 | 70 | 7.1 | 10.985 | 2.873 | 2.292 | 33.21166 |
| 3 | 126 | 10.1 | 15 | 0.65 | 0.5 | 59.49033 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.703 | 1 | 1.84666 / 23.82 | element 1 |
| 2 | 13.043 | 0.1 | air |  |
| 3 | 13.043 | 2.8 | 1.48749 / 70.44 | element 2 |
| 4 | 49.391 | d4 | air |  |
| 5 | -82.538 | 0.7 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 9.877 | 1.3 | air |  |
| 7 | 11.569 | 1.5 | 1.84666 / 23.82 | element 4 |
| 8 | 20.376 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 8.271 | 3.2 | 1.48749 / 70.44 | element 5 |
| 11 | -57.085 | 0.1 | air |  |
| 12 | 22.188 | 1.2 | 1.84666 / 23.82 | element 6, asphere |
| 13 | 11.951 | 0.7 | air |  |
| 14 | -406504.062 | 2.5 | 1.48749 / 70.44 | element 7 |
| 15 | -9.546 | d15 | air |  |
| 16 | -14.507 | 2.4 | 1.62017 / 24.01 | element 8, asphere |
| 17 | -9.24 | 0.95 | air | asphere |
| 18 | -7.979 | 0.8 | 1.7545 / 51.57 | element 9 |
| 19 | infinity | d19 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.0142E-05 | -2.6311E-08 | -2.3454E-08 | 9.03E-10 | -1.112E-11 |
| 12 | 0 | -3.1379E-04 | 1.0567E-06 | -3.9053E-07 | 1.4936E-08 | -2.4728E-10 |
| 16 | 0 | 8.2022E-05 | -1.0607E-06 | 1.7515E-07 | -2.4991E-09 | -1.9148E-12 |
| 17 | 0 | -6.8833E-05 | 2.5075E-06 | -5.7735E-08 | 2.8228E-09 | -5.1055E-11 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 19 | 0.000258403 | 7.54573E-06 | -3.49205E-07 | 1.3535E-09 | 6.45101E-11 | -5.83544E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | Embodiment 23, in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Embodiment 23, in text.md |
| f_3 | focal length | position 3 | 126 | mm | 0.504 | printed | Embodiment 23, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** A4 of surface 17 is printed 0.68833E-04. Only with the minus sign is the
  picture sharp at the three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
