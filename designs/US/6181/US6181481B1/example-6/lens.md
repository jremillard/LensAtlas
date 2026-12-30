# Endoscope objective, 4 elements, 1 mm

- lens: US6181481B1/example-6
- source: US6181481B1
- example: Example 6 (Table 6) in text.md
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
| 1 | infinity | 0.3054 | 1.725 / 56.9 | element 1 |
| 2 | 0.5477 | 0.4761 | air |  |
| 3 | 3.6638 | 1.4507 | 1.8144 / 24.9 | element 2, asphere, diffractive |
| 4 | -2.0784 | 0 | air |  |
| 5 | infinity | 0.4658 | 1.8081 / 25.3 | element 3, stop |
| 6 | 0.5393 | 0.7636 | 1.7782 / 48.4 | element 4 |
| 7 | -1.6655 | 0.649 | air |  |
| 8 | infinity | 2.9091 | 1.5163 / 64.1 |  |
| 9 | infinity | -0.09624256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.964E-01 | 3.6461E-01 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | 3.560285e-07 | 0.0001060511 | 0.004851882 | 0.1090437 | -2.704956 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 6 (Table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a flat surface on the front of the lens behind it, as the text says.
- The sign of the diffractive terms follows from the text: a positive E gives a lens of negative
  power.
- The text of the patent prints the coefficients B and C as "3.6461 x 10^-1" and "o*o"; C is read as
  0.0.
- The table was read by an AI from the text of the patent and traced before it was taken.
