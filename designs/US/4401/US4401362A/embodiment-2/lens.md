# Laser scanning lens, 3 elements, 1 mm, f/50

- lens: US4401362A/embodiment-2
- source: US4401362A
- example: Embodiment 2 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 50
- half_field_deg: 25.5
- wavelength_um: 0.6328
- reading: AI

## Description

A lens by Olympus that draws a laser beam from a rotating polygon mirror over a straight line, with
the spot moving in proportion to the angle (f-theta lens). It has three elements. The focal length
is 1 mm at f/50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 632.8 nm, Abbe number at the d line.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.1721 | 0.0333 | 1.72309 / 28.46 | element 1 |
| 2 | -0.0878 | 0.0072 | air |  |
| 3 | -0.0868 | 0.0228 | 1.72309 / 28.46 | element 2 |
| 4 | -0.2394 | 0.0404 | air |  |
| 5 | -12.2004 | 0.0469 | 1.72309 / 28.46 | element 3 |
| 6 | -0.4712 | 1.150404 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Embodiment 2 in text.md |
| front | focal length of surfaces 1 to 4 |  | -1.434 | mm | 0.01 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance between the rotating mirror and surface 1. Radii and distances have
  four decimals, so the focal length follows to about half a percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
