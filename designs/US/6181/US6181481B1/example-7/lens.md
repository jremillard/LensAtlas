# Endoscope objective, 5 elements, 1 mm

- lens: US6181481B1/example-7
- source: US6181481B1
- example: Example 7 (Table 7) in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for
endoscope". It has 5 elements and 1 aspheric surface. The focal length is 1 mm.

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
| 1 | infinity | 0.2145 | 1.7517 / 52.8 | element 1, diffractive |
| 2 | 0.4607 | 0.2306 | air |  |
| 3 | 1.5713 | 0.5256 | 1.8 / 25 | element 2, asphere, diffractive |
| 4 | 3.094 | 0.0268 | air |  |
| 5 | infinity | 0.5242 | 1.555 / 44.7 | element 3, stop |
| 6 | -0.7516 | 0.0536 | air |  |
| 7 | infinity | 0.5631 | 1.7304 / 55 | element 4 |
| 8 | -0.6057 | 0.2145 | 1.8 / 25 | element 5 |
| 9 | -1.6274 | 0.5095 | air |  |
| 10 | infinity | 2.5207 | 1.5163 / 64.1 |  |
| 11 | infinity | -0.1137117 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 8.4237E-02 | 1.0972E+00 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | 2.069305e-06 | 0.0007057538 | 0.08979644 | -0.06712826 | -0.3914724 |
| 3 | 1.542977e-06 | 6.596207e-05 | 0.003761446 | 0.6385882 | 71.27678 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 7 (Table 7) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a flat surface on the front of the lens behind it, as the text says.
- The sign of the diffractive terms follows from the text: a positive E gives a lens of negative
  power.
- The first surface is flat, with grooves; its aspheric coefficients are all zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
