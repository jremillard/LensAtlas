# Eyepiece of two flat-sided plastic lenses with a diffractive surface, 10 mm

- lens: US6130785A/table-6
- source: US6130785A
- example: Table 6, embodiment 5
- type: eyepiece
- elements: 3
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.01
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A simple eyepiece of the Ramsden type by Asahi Kogaku (Pentax), two plastic lenses with their round
sides facing each other, moved so that the eye can stay farther away. A thin plate with a pattern of
fine rings between the lenses cancels the color fringes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent lists the lens from the picture to the eye. It is turned round here, so that the light
  starts at the eye: the order is reversed and all radii have the other sign.
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 587.6
  nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative C2 focuses. The
  patent prints P2 in wavelengths per mm².

## System

- Object at a distance of -1000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.49176 / 57.4 | element 1 |
| 2 | -8 | 3 | air |  |
| 3 | infinity | 0 | 1.49176 / 57.4 | element 2 |
| 4 | 65 | 3.1 | air | diffractive |
| 5 | 8 | 2 | 1.49176 / 57.4 | element 3 |
| 6 | infinity | 4.82 | air |  |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 4 | -3.7830638E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.01 | mm | 0.04 | printed | table 6 |
| bf | distance from the last surface to the image |  | 4.82 | mm | 0.02 | printed | table 6, row S |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye. The table prints its size (2 mm) and not its distance.
- Object distance: not printed. In all tables the picture lies 0.096 mm nearer than the focus for
  parallel light. That is an eye setting of -1 dioptre, which is usual, so the light is given as
  spreading from a point 1000 mm away.
- The focal length of the diffractive surface alone comes out at 132.17 mm; 132.17 mm is printed.
- The plate with the rings has no thickness in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
