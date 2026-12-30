# Diffractive collimator for an optical disc head, 1 element, 14 mm

- lens: US6418108B1/example-2
- source: US6418108B1
- example: Example 2, table 2 in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.635
- reading: AI

## Description

A flat plate with fine rings, used as the collimator of an optical head by Sony for discs with a
thin cover layer. The light starts 14 mm in front of the plate and leaves it parallel. The plate is
moved along the axis to correct the spherical aberration that a cover layer of the wrong thickness
makes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm. The Abbe number is the one at the d line.
- Diffractive surface: the table C2 C4 … gives the added path difference in mm, C2 r² + C4 r⁴ + …,
  at 635 nm in the first order. A negative C2 brings light together.

## System

- Object at a distance of 14 from surface 1.
- Stop: surface 3.
- Aperture: 4.5 mm diameter at the stop.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.515014 / 64.17 | diffractive, element 1 |
| 2 | infinity | 0.86 | air |  |
| 3 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -3.5714E-02 | 4.5549E-05 | -1.1354E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | distance of the front focus from surface 1, where the light starts |  | 14 | mm | 0.06 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture on the side of the light source is printed as 0.16. The diameter at the
  stop is calculated from it.
- The refractive index is for 635 nm, the wavelength of the head; the Abbe number is the usual one.
- Check with real rays: up to the printed numerical aperture of 0.16 on the side of the light
  source, all light leaves parallel within 0.000001 radians. This proves all the terms.
- The objective behind it (numerical aperture 0.85) is not printed. The patent prints 0.1891 for the
  magnification of both together.
- The table was read by an AI from the text of the patent and traced before it was taken.
