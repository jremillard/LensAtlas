# Mirror telephoto lens, 800 mm, f/2.8

- lens: US4840472A/example-2
- source: US4840472A
- example: Example 2, in text.md
- type: telescope, mirrors and lenses
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 800
- f_number: 2.8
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
| 1 | sphere | 650 | 30 | 1.51633 / 64.1 |  |
| 2 | sphere | 590.99 | 957 | air |  |
| 3 | sphere | -2115.38 | -725.7 | mirror | main mirror |
| 4 | sphere | infinity | 212.2 | mirror | flat mirror, drawn straight |
| 5 | sphere | 222.27 | 9 | 1.80518 / 25.4 |  |
| 6 | sphere | 1775.86 | 31.97 | air |  |
| 7 | sphere | 3051.63 | 4 | 1.80518 / 25.4 |  |
| 8 | sphere | 107.35 | 12.76 | 1.49782 / 66.8 |  |
| 9 | sphere | -1078.06 | 89.64091 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 800 | mm | 3.2 | printed | table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 808.793). The
  rays of the whole beam meet within 0.2 wavelengths, so the table is right. The patent gives the
  round value 800 mm for both examples.
- The patent prints the distance behind the main mirror without a sign. It is negative here, because
  the light goes back.
- The flat mirror stands at an angle and sends the light sideways. The table is drawn straight.
- Aperture: the flat mirror covers the middle of the beam. Its size is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
