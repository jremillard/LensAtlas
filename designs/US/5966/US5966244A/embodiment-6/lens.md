# Eyepiece lens with two diffractive faces, embodiment 6, 20 mm

- lens: US5966244A/embodiment-6
- source: US5966244A
- example: Embodiment 6, table 6 in text.md
- type: viewfinder eyepiece
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece for the viewfinder of a camera by Minolta, from the patent "Viewfinder optical system".
It is a single plastic lens. Both faces carry a pattern of fine rings that bends the light a little
and takes away the color fringes a single lens has.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r^2 in mm at the design wavelength of
  546.07 nm, first order. At another wavelength λ the path is φ λ / 546.07. A negative C2 focuses.
  The patent prints the phase as (2π/λ) C1 h²; C1 is the C2 of the table here.

## System

- Object at a distance of 18.199 from surface 1.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.201 | 5 | 1.49329 / 57.82 | element 1, asphere, diffractive |
| 2 | -18.497 | 17 | air | diffractive |
| 3 | infinity |  | air | stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -6.92E-05 |

| surface | C2 |
|---|---|
| 1 | -5.000000E-03 |
| 2 | 2.870000E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | Embodiment 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the indices of all examples are those of the e line (546.1 nm). The head said
  the d line before.
- The object is the ground glass, 18.199 mm in front of the lens. The light leaves with -3.6
  dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
