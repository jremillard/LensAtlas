# Optical disc lens, 1 elements, 3.003 mm

- lens: US5978140A/embodiment-1
- source: US5978140A
- example: Embodiment 1 in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.003
- wavelength_um: 0.78
- reading: AI

## Description

An optical disc lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Method for designing
diffractive lenses". It has 1 elements and 2 aspheric surfaces. The focal length is 3.003 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are for 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 780 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.3033.
- Field: not given in the text.
- Image plane: near the back of the disc cover. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.988 | 1.72 | 1.53677 | element 1, diffractive, asphere |
| 2 | -6.753 | 1.3 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 | disc |
| 4 | infinity | 0.004743392 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.51 | -5.68E-05 | -1.885E-04 | 6.15E-05 | -6.84E-05 |
| 2 | 0 | 1.651E-02 | -4.481E-03 | 4.893E-04 | -8.8E-05 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.004150614 | -0.0002511132 | 1.312584E-05 | 8.41776E-06 | -4.756908E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.003 | mm | 0.012 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture is 0.55.
- The phase of surface 1 is printed in waves of 780 nm (-5.3213, -0.32194, 0.016828, 0.010792 and
  -0.0060986 for the powers 2 to 10) and is multiplied by the wavelength here.
- The patent cuts the front face into rings with steps; the table gives a slightly different base
  curve inside the rings (radius 1.987959). Here the face is listed as the base curve and the smooth
  phase.
- The table was read by an AI from the text of the patent and traced before it was taken.
