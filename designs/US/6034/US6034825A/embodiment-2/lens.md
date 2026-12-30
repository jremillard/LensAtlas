# 20x microscope objective made of 3 rods of gradient glass, NA 0.5

- lens: US6034825A/embodiment-2
- source: US6034825A
- example: Embodiment 2, in text.md
- type: microscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 9.0
- magnification: -20
- numerical_aperture: 0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A 20x microscope objective by Olympus made only of gradient glass, whose index changes with the
distance from the axis. Two rods at the specimen are cemented to each other, and a third one with
flat faces follows after an air space. Four of the five faces are flat. The light behind it is
parallel, for a tube lens of 180 mm.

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
| 1 | infinity | 14.274 | gradient 3 | patent surface 5 |
| 2 | infinity | 8.756 | air | patent surface 4 |
| 3 | infinity | 15.758 | gradient 2 | patent surface 3 |
| 4 | infinity | 8.101 | gradient 1 | patent surface 2 |
| 5 | 6.904 | 2.1117 | air | to the specimen, patent surface 1 |

Materials are gradient glasses of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -6.0687E-03 | 4.3315E-06 | 1.1063E-08 |
| 1 | 0.6563 | 1.74437 | -6.0687E-03 | 4.3314E-06 | 1.1063E-08 |
| 1 | 0.4861 | 1.76312 | -6.0688E-03 | 4.3315E-06 | 1.1064E-08 |
| 2 | 0.5876 | 1.65 | -2.9606E-03 | 4.2323E-06 | 8.7745E-10 |
| 2 | 0.6563 | 1.64645 | -2.952E-03 | 4.2323E-06 | 8.7744E-10 |
| 2 | 0.4861 | 1.65827 | -2.9808E-03 | 4.2323E-06 | 8.7746E-10 |
| 3 | 0.5876 | 1.65 | 3.9609E-04 | 2.3771E-06 | 5.6357E-09 |
| 3 | 0.6563 | 1.64512 | 3.961E-04 | 2.3771E-06 | 5.6352E-09 |
| 3 | 0.4861 | 1.66137 | 3.9609E-04 | 2.3773E-06 | 5.6352E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | heading of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no working distance and no cover glass. The last thickness is the paraxial focus
  in air. In air the light at the edge of the aperture focuses 9 µm nearer to the lens than the
  light at the axis; with the usual cover glass of 0.17 mm in front of the specimen all light comes
  together within 0.4 µm. So the lens is made for a cover glass.
- The magnification counts with a tube lens of 180 mm, whose table the patent prints too (paragraph
  72 of the text).
- The table was read by an AI from the text of the patent and traced before it was taken.
