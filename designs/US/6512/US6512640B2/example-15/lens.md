# Objective for optical discs, one lens, 1.765 mm, NA 0.85, 405 nm

- lens: US6512640B2/example-15
- source: US6512640B2
- example: Example 15 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective by Konica for optical discs with a very large aperture and a thin cover layer (0.1 mm),
made of one lens with two aspheric faces. Rings on the front face correct the color error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ + C12
  r¹² + C14 r¹⁴ + C16 r¹⁶ in mm at 405 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.0005.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.23647 | 2.532 | 1.52523 / 59.5 | objective, diffractive, asphere |
| 2 | -1.18419 | 0.336 | air | asphere |
| 3 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 4 | infinity | -0.0003785 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.68816 | 1.7621E-02 | 3.216E-03 | 1.7762E-03 | 2.8747E-04 | -1.7669E-04 | 9.4949E-05 | 1.7955E-05 |
| 2 | -41.704463 | 3.62699E-01 | -5.34069E-01 | 3.54745E-01 | -7.93612E-02 | -2.52257E-04 | 0 | 0 |

Diffractive terms, in mm of light path at 0.405 µm:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 | C16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.020985 | -0.0026478 | -0.00031346 | -6.3327E-05 | -4.5002E-05 | -2.0458E-05 | -1.051E-05 | 3.6615E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is 0.003 waves (rms) at the best focus; the patent prints 0.010.
- The table was read by an AI from the text of the patent and traced before it was taken.
