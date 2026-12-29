# Telescope objective with mirrors for 100 mm, F/8

- lens: US4188091A/embodiment-1
- source: US4188091A
- example: Embodiment 1, in text.md
- type: telescope, mirrors and lenses
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A compact telephoto lens with mirrors, by Olympus. The light goes through a lens with a ring shape,
is reflected by the silvered back of a second lens, returns through the first lens, is reflected by
a small silvered lens cemented or fixed to its middle, and goes through two small lenses and the
middle of the second lens to the image. The numbers are scaled to a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 51.642 | 2.201 | 1.72 / 46.03 | patent surface r1 |
| 2 | sphere | 86.371 | 13.209 | air | patent surface r2 |
| 3 | sphere | -32.376 | 1.761 | 1.56384 / 60.69 | patent surface r3 |
| 4 | sphere | -48.693 | -1.761 | mirror | mirror, back of the lens, patent surface r4 |
| 5 | sphere | -32.376 | -13.209 | air | patent surface r3 |
| 6 | sphere | 86.371 | -2.201 | 1.72 / 46.03 | patent surface r2 |
| 7 | sphere | 51.642 | -0.4 | air | patent surface r1 |
| 8 | sphere | -23.181 | -0.781 | 1.56444 / 43.78 | patent surface r5 |
| 9 | sphere | -29.039 | 0.781 | mirror | mirror, back of the lens, patent surface r6 |
| 10 | sphere | -23.181 | 0.4 | air | patent surface r5 |
| 11 | sphere | 51.642 | 2.201 | 1.72 / 46.03 | patent surface r1 |
| 12 | sphere | 86.371 | 9.006 | air | patent surface r2 |
| 13 | sphere | -10.258 | 0.3 | 1.713 / 53.89 | patent surface r7 |
| 14 | sphere | 803.637 | 3.903 | 1.64769 / 33.8 | patent surface r8 |
| 15 | sphere | -32.376 | 1.761 | 1.56384 / 60.69 | patent surface r3 |
| 16 | sphere | -48.693 | 10.78639 | air | patent surface r4 |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number. A mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes several times through the same glasses, so surfaces are listed several times, as in
  the patent.
- The focal length of the table is 100.0.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
