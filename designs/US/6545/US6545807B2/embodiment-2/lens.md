# DVD objective with diffractive rings, f 3 mm, NA 0.65

- lens: US6545807B2/embodiment-2
- source: US6545807B2
- example: Tables 5 and 6 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.0
- numerical_aperture: 0.65
- wavelength_um: 0.65
- reading: AI

## Description

A plastic objective lens by Pentax (Asahi Kogaku) that keeps its spherical aberration when its
refractive index changes with temperature. Fine rings on one surface work together with the aspheric
lens. This is the second embodiment, for optical discs; here the rings are on the rear surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ in mm at the design wavelength
  of 0.65 um, first order. At another wavelength λ the path is φ λ / 0.65 (λ in um). A negative C2
  focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: numerical aperture 0.65.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.95 | 1.52 | 1.54082 | element 1, asphere |
| 2 | -7.022 | 1.42 | air | asphere, diffractive |
| 3 | infinity | 1.2 | 1.58000 | disc cover layer |
| 4 | infinity | 3.306e-06 | air | to the image |

Materials are refractive indices at 650 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -3.37384E-04 | -3.63454E-04 | 1.08435E-04 | -9.79109E-05 | 2.29104E-05 |
| 2 | 0 | 2.71844E-02 | -6.27195E-03 | 1.16588E-03 | -6.6128E-05 | -4.00825E-06 |

| surface | C4 | C6 |
|---|---|---|
| 2 | -7.10002E-03 | 6.91769E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 650 nm | 3 | mm | 0.012 | printed | Tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
