# DVD objective for DVD and CD, 1 element with grating, NA 0.6, 658 nm

- lens: US6741539B2/embodiment-2-dvd
- source: US6741539B2
- example: Table 4 and Table 5 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.1432
- numerical_aperture: 0.6
- wavelength_um: 0.658
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads both DVD and CD, from the patent "Optical system for
optical disc drive". Light comes straight from the laser module without a collimator. Fine steps on
the front face act differently on the two wavelengths and so correct the different thickness of the
two discs. This file is the DVD at 658 nm; the other disc has its own file.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 658 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 658 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 10 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.08592.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.51 | cover glass of the laser |
| 2 | infinity | 11.3 | air |  |
| 3 | 1.956 | 2.27 | 1.54052 | element 1, diffractive, asphere |
| 4 | -4.305 | 1.73 | air | asphere |
| 5 | infinity | 0.6 | 1.57896 | cover layer of the disc |
| 6 | infinity | 0 | air | recorded layer |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.43 | -7.81E-03 | -2.29E-04 | -8.73E-05 | 9.45E-06 | -1.04E-05 |
| 4 | 0 | 2.431E-02 | 9.82E-05 | -2.593E-03 | 7.182E-04 | -6.844E-05 |

Diffractive terms, in mm of light path at 0.658 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | 0.000658 | -0.00142128 | -0.0001242304 | 2.04638E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1432 |  | 0.0015 | printed | Table 4 and Table 5 in text.md |
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.003 | printed | Table 4 and Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The path of the grating is printed in wavelengths and is multiplied by the wavelength here.
- The patent does not print the index of the disc. The usual values of polycarbonate are used:
  1.57896 at 658 nm and 1.57315 at 785 nm.
- The numerical aperture is 0.6 at the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
