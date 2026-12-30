# 10x microscope objective made of 2 rods of gradient glass, NA 0.25

- lens: US6034825A/embodiment-1
- source: US6034825A
- example: Embodiment 1, in text.md
- type: microscope objective
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 18.0
- magnification: -10
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A 10x microscope objective by Olympus made only of gradient glass, whose index changes with the
distance from the axis. Two rods are cemented to each other, and nothing else is needed. The light
behind it is parallel, for a tube lens of 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the specimen. The patent does not print its distance. The last thickness is the
  paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.48 | 29.032 | gradient 2 | patent surface 3 |
| 2 | -13.707 | 12.822 | gradient 1 | patent surface 2 |
| 3 | 8.63 | 7.1366 | air | to the specimen, patent surface 1 |

Materials are gradient glasses of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -4.9653E-03 | 2.7479E-05 | -1.0533E-07 |
| 1 | 0.6563 | 1.74437 | -4.944E-03 | 2.7378E-05 | -1.0494E-07 |
| 1 | 0.4861 | 1.76312 | -5.0152E-03 | 2.7713E-05 | -1.0623E-07 |
| 2 | 0.5876 | 1.65 | -7.3967E-05 | 1.5565E-06 | 1.8936E-09 |
| 2 | 0.6563 | 1.64645 | -7.3969E-05 | 1.5508E-06 | 1.8866E-09 |
| 2 | 0.4861 | 1.65827 | -7.3961E-05 | 1.5698E-06 | 1.9098E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | heading of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no working distance and no cover glass. The last thickness is the paraxial focus
  in air. Over the aperture the focus moves by up to 7 µm, with or without a cover glass of 0.17 mm;
  the two objectives of higher aperture in this patent are made for one.
- The magnification counts with a tube lens of 180 mm, whose table the patent prints too (paragraph
  72 of the text).
- The table was read by an AI from the text of the patent and traced before it was taken.
