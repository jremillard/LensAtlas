# 40x microscope objective made of 3 rods of gradient glass, NA 0.65

- lens: US6034825A/embodiment-3
- source: US6034825A
- example: Embodiment 3, in text.md
- type: microscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- magnification: -40
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: AI

## Description

A 40x microscope objective by Olympus made only of gradient glass, whose index changes with the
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.85.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the specimen. The patent does not print its distance. The last thickness is the
  paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10.581 | gradient 3 | patent surface 5 |
| 2 | infinity | 8.655 | air | patent surface 4 |
| 3 | infinity | 20.16 | gradient 2 | patent surface 3 |
| 4 | infinity | 8.954 | gradient 1 | patent surface 2 |
| 5 | 6.94 | 0.7223 | air | to the specimen, patent surface 1 |

Materials are gradient glasses of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -6.1154E-03 | -1.0888E-05 | 3.0435E-07 |
| 1 | 0.6563 | 1.74437 | -6.1153E-03 | -1.0888E-05 | 3.0435E-07 |
| 1 | 0.4861 | 1.76312 | -6.1154E-03 | -1.0888E-05 | 3.0436E-07 |
| 2 | 0.5876 | 1.65 | -3.2278E-03 | 5.1066E-06 | 5.4217E-10 |
| 2 | 0.6563 | 1.64645 | -3.2203E-03 | 5.1066E-06 | 5.4217E-10 |
| 2 | 0.4861 | 1.65827 | -3.2454E-03 | 5.1067E-06 | 5.4218E-10 |
| 3 | 0.5876 | 1.65 | 3.2002E-03 | 3.9891E-06 | 9.6981E-08 |
| 3 | 0.6563 | 1.64512 | 3.2002E-03 | 3.989E-06 | 9.6973E-08 |
| 3 | 0.4861 | 1.66137 | 3.2001E-03 | 3.9894E-06 | 9.7001E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.02 | printed | heading of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: N2 of gradient 1 at the F line is printed as -6.10888 x 10^-4. It is taken as
  -0.10888 x 10^-4, as at the other two lines.
- The patent prints no working distance and no cover glass. The last thickness is the paraxial focus
  in air. In air the light at the edge of the aperture focuses 20 µm nearer to the lens than the
  light at the axis; with the usual cover glass of 0.17 mm in front of the specimen all light comes
  together within 1.8 µm. So the lens is made for a cover glass.
- The magnification counts with a tube lens of 180 mm, whose table the patent prints too (paragraph
  72 of the text).
- The table was read by an AI from the text of the patent and traced before it was taken.
