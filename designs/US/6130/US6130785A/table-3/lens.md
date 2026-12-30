# Eyepiece of two flat-sided plastic lenses with a diffractive surface, 10 mm

- lens: US6130785A/table-3
- source: US6130785A
- example: Table 3, embodiment 2
- type: eyepiece
- elements: 2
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
sides facing each other, moved so that the eye can stay farther away. A pattern of fine rings on one
surface cancels the color fringes at the edge of the picture.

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
| 2 | -8 | 6.1 | air |  |
| 3 | 9 | 2 | 1.49176 / 57.4 | element 2, diffractive |
| 4 | infinity | 4.82 | air |  |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 3 | -3.4149575E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.01 | mm | 0.04 | printed | table 3 |
| bf | distance from the last surface to the image |  | 4.82 | mm | 0.02 | printed | table 3, row S |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye. The table prints its size (2 mm) and not its distance.
- Object distance: not printed. In all tables the picture lies 0.096 mm nearer than the focus for
  parallel light. That is an eye setting of -1 dioptre, which is usual, so the light is given as
  spreading from a point 1000 mm away.
- The focal length of the diffractive surface alone comes out at 146.41 mm; 146.41 mm is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
