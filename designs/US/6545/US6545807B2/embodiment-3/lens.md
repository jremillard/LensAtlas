# DVD objective with diffractive rings, f 3 mm, NA 0.65

- lens: US6545807B2/embodiment-3
- source: US6545807B2
- example: Tables 8 and 9 in text.md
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
lens. This is the third embodiment, for optical discs.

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
| 1 | 1.896 | 1.964 | 1.54082 | element 1, asphere, diffractive |
| 2 | -7.154 | 1.15 | air | asphere |
| 3 | infinity | 1.2 | 1.58000 | disc cover layer |
| 4 | infinity | -0.000360496 | air | to the image |

Materials are refractive indices at 650 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -2.59771E-03 | -6.11913E-04 | -2.75999E-05 | -1.2E-05 | 3.09023E-06 |
| 2 | 0 | 2.56805E-02 | -6.24705E-03 | 1.37772E-03 | -1.46118E-04 | 2.52022E-06 |

| surface | C4 | C6 |
|---|---|---|
| 1 | -2.13295E-03 | -3.96152E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | at 650 nm | 3 | mm | 0.012 | printed | Tables 8 and 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
