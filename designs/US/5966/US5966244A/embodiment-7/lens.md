# Eyepiece lens with two diffractive faces, embodiment 7, 20 mm

- lens: US5966244A/embodiment-7
- source: US5966244A
- example: Embodiment 7, table 7 in text.md
- type: viewfinder eyepiece
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for the viewfinder of a camera by Minolta, from the patent "Viewfinder optical system".
It is a single plastic lens. Both faces carry a pattern of fine rings that bends the light a little
and takes away the color fringes a single lens has.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r^2 in mm at the design wavelength of
  587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative C2 focuses.
  The patent prints the phase as (2π/λ) C1 h²; C1 is the C2 of the table here.

## System

- Object at a distance of 18 from surface 1.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.419 | 5 | 1.49329 / 57.82 | element 1, asphere, diffractive |
| 2 | -22.112 | 17 | air | diffractive |
| 3 | infinity |  | air | stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -7.83E-05 |

| surface | C2 |
|---|---|
| 1 | -7.950000E-04 |
| 2 | -7.950000E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | Embodiment 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the ground glass, 18 mm in front of the lens. The light leaves with -3.9 dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
