# Lithography lens with a zone plate, 8 elements, 5x reduction, NA 0.35

- lens: US5627679A/embodiment-1
- source: US5627679A
- example: Table 1 in text.md
- type: lithography, lenses
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.168
- magnification: 0.2
- wavelength_um: 0.24838
- reading: AI

## Description

A lens by Olympus that makes a picture of a mask on a wafer, five times smaller, in the light of an
excimer laser (248.4 nm). All lenses are of fused silica. A zone plate near the stop focuses a part
of the light and corrects the color error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of fused silica at 248.38 nm, as printed.
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 248.4
  nm, first order. At another wavelength λ the path is φ λ / 248.4. A negative C2 focuses.

## System

- Object at a distance of 186.0383 from surface 1.
- Stop: surface 8.
- Aperture: numerical aperture 0.35. This is on the side of the image.
- Field: image heights up to 1.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.4054 | 8 | 1.508338 | element 1 |
| 2 | 355.8106 | 1.6 | air |  |
| 3 | 28.7353 | 8 | 1.508338 | element 2 |
| 4 | 40.648 | 7.7 | air |  |
| 5 | -97.0751 | 2.6 | 1.508338 | element 3 |
| 6 | 15.3467 | 4.3 | air |  |
| 7 | infinity | 3.7 | 1.508338 | element 4 |
| 8 | infinity | 3.2 | air | stop |
| 9 | -17.778 | 15.2 | 1.508338 | element 5 |
| 10 | -23.623 | 15.4 | air |  |
| 11 | 31.7739 | 12 | 1.508338 | element 6 |
| 12 | -90.9941 | 5.1 | air |  |
| 13 | 26.0485 | 10.6 | 1.508338 | element 7 |
| 14 | -58.403 | 1.6 | air |  |
| 15 | -35.7916 | 8.5 | 1.508338 | element 8 |
| 16 | 38.9539 | 6.459748 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | C2 |
|---|---|
| 8 | -0.007838895 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.2 |  | 0.0004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the zone plate as a thin layer with an index of 10001 and the surface z = 0.5
  x 1.567779E-06 s². This is an optical path of 7.838895E-03 s² in mm. The zone plate must focus:
  only then the magnification is the printed 1/5.
- In the real zone plate the inner part (to 4.5 mm) works in the second order of diffraction and the
  outer part in the fourth. The path is the same.
- The stop is at the zone plate, as the text says.
- The table was read by an AI from the text of the patent and traced before it was taken.
