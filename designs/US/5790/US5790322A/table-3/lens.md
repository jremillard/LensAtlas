# Fresnel magnifier for a car instrument panel, 305 mm

- lens: US5790322A/table-3
- source: US5790322A
- example: Table 3
- type: eyepiece
- elements: 2
- surfaces: Fresnel
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 305.031
- wavelength_um: 0.5876
- reading: AI

## Description

A large flat plastic magnifier in front of the instruments of a car. It makes them look 1.7 times
larger and farther away, so that the driver need not refocus so much. Two plates with rings face
each other. That keeps the picture straight when both eyes look through off the middle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object is the instrument panel.

## System

- Object at a distance of 145 from surface 1.
- Stop: -777.25 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 5 mm
  for drawings.
- Field: object heights up to 79.
- No image: the lens is a magnifier. It makes a virtual image behind the panel, which the eye looks
  at.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25 | 1.49430/58.15 |  |
| 2 | -284 | 0.75 | air |  |
| 3 | 321 | 1.5 | 1.49430/58.15 | asphere |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -1.04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 305.031 | mm | 1.22 | printed | table 3, F |

## Printed but not compared

- Back focal lengths, principal points and the tables of aberrations. See [text.md](../text.md).

## Notes

- Stop: the pupil of the eye, about 750 mm behind the lens. The table does not have it.
- Each lens is a thin plate with rings, a Fresnel lens. The table gives the shape of one full
  surface, without the rings.
- The table of the patent has the panel as surface 1. The numbers of the surfaces are one lower
  here.
- The first plate is really 25 thick: the printed front principal point, 162.083, only follows with
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.
