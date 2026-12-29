# Mirror telephoto lens, 800 mm, f/3.2

- lens: US4840472A/example-1
- source: US4840472A
- example: Example 1, in text.md
- type: telescope, mirrors and lenses
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 800
- f_number: 3.2
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast long telephoto lens by Asahi (Pentax). A weak lens in front is followed by a concave
mirror, a flat mirror that turns the light, and three small lenses in front of the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -520 | 25 | 1.51633 / 64.1 |  |
| 2 | sphere | -551.73 | 800 | air |  |
| 3 | sphere | -2263.08 | -743.4 | mirror | main mirror |
| 4 | sphere | infinity | 110 | mirror | flat mirror, drawn straight |
| 5 | sphere | 229.67 | 10 | 1.80518 / 25.4 |  |
| 6 | sphere | 363.36 | 33.66 | air |  |
| 7 | sphere | 1941.13 | 5 | 1.80518 / 25.4 |  |
| 8 | sphere | 251.52 | 8.15 | 1.51633 / 64.1 |  |
| 9 | sphere | -891.392 | 183.899 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 800 | mm | 3.2 | printed | table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the distance behind the main mirror without a sign. It is negative here, because
  the light goes back.
- The flat mirror stands at an angle and sends the light sideways. The table is drawn straight.
- Aperture: the flat mirror covers the middle of the beam. Its size is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
