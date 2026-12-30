# Endoscope objective, 4 elements, 1 mm

- lens: US6181481B1/example-3
- source: US6181481B1
- example: Example 3 (Table 3) in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for
endoscope". It has 4 elements and 1 aspheric surface. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.
- The patent prints the phase Φ = 2π φ / λ in radians, with the terms E, F, G, H and I. They were
  converted.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28564 | 1.745 / 53.5 | element 1 |
| 2 | 0.8253 | 0.49852 | air | asphere, diffractive |
| 3 | -5.863 | 1.3563 | 1.81 / 24.5 | element 2 |
| 4 | -1.6276 | 0 | air |  |
| 5 | infinity | 0.50686 | 1.7624 / 27.2 | element 3, stop |
| 6 | 0.6165 | 0.7141 | 1.7357 / 54.4 | element 4 |
| 7 | -1.5814 | 0.60699 | air |  |
| 8 | infinity | 2.71358 | 1.5163 / 64.1 |  |
| 9 | infinity | -0.1002738 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 1.2304E-01 | 2.043E+01 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | 9.820477e-07 | 9.05661e-05 | 0.007618749 | 0.3693176 | 1.318063 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a flat surface on the front of the lens behind it, as the text says.
- The sign of the diffractive terms follows from the text: a positive E gives a lens of negative
  power.
- The table was read by an AI from the text of the patent and traced before it was taken.
