# Zoom lens for compact cameras, 2 elements, 31 to 60 mm, f/5.52 to 10.67

- lens: US6236515B1/embodiment-4
- source: US6236515B1
- example: Embodiment 4, in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 60
- f_number: 5.52 to 10.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 31 to 60 mm at f/5.52 to 10.67. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 + C14 r^14 in mm at the design wavelength of 587.6 nm, first order. At another wavelength
  λ the path is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 31 | 5.52 | 22.09 | 7.07869 |
| 2 | 42 | 7.47 | 17.436 | 17.71359 |
| 3 | 60 | 10.67 | 13.5 | 35.11479 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.2 | air |  |
| 2 | infinity | 1.5 | air | stop |
| 3 | -8.195 | 4.378 | 1.53172 / 48.84 | element 1, asphere |
| 4 | -6.138 | d4 | air | diffractive, asphere |
| 5 | 66.544 | 1.2 | 1.744 / 44.93 | element 2, asphere |
| 6 | 14.731 | d6 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.11056E-03 | 1.53367E-05 | -1.6853E-05 | 2.11303E-06 | -9.25267E-08 | -7.5186E-09 | 6.32422E-10 |
| 4 | 0 | -1.23419E-04 | 1.4398E-05 | -1.95791E-06 | 6.73502E-08 | 0 | 0 | 0 |
| 5 | 0 | -6.03854E-04 | 8.81688E-06 | -1.07481E-07 | 1.98229E-09 | -2.8143E-11 | 1.93397E-13 | -4.89754E-16 |
| 6 | 0 | -6.41492E-04 | 7.97796E-06 | -5.39403E-08 | 1.35213E-10 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.00173581 | -3.89151E-06 | 3.09476E-06 | -1.17102E-06 | 1.50674E-07 | -8.02067E-09 | 1.44664E-10 |
| 6 | 0.0022 | -5.022E-05 | 1.35581E-06 | -1.90929E-08 | 1.29229E-10 | -3.40571E-13 | 5.52881E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | Embodiment 4, in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | Embodiment 4, in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Embodiment 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
