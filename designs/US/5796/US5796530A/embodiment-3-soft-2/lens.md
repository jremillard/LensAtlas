# Soft-focus lens, embodiment 3, soft, front group turned round, 79.673 mm, f/5.21

- lens: US5796530A/embodiment-3-soft-2
- source: US5796530A
- example: Embodiment 3, table 3, second soft-focus configuration in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 79.673
- f_number: 5.21
- half_field_deg: 12.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with a switch for soft pictures by Nikon, from the patent "Lens system with switchable
soft focus". This is the second soft state: the rear meniscus is taken out and the front pair is
turned round behind the stop, which gives a still stronger spherical error and glow.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 16.6667 | air | stop |
| 2 | -59.2046 | 1.1667 | 1.80384 / 33.89 | element 1 |
| 3 | 53.8486 | 5.3333 | 1.74443 / 49.52 | element 2 |
| 4 | -28.7942 | 83.9509 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.673 | mm | 0.319 | printed | Embodiment 3, table 3, second soft-focus configuration in text.md |
| bf | paraxial focus from the last surface |  | 83.9509 | mm | 0.02 | printed | Embodiment 3, table 3, second soft-focus configuration in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The other soft state of this lens is in the folder beside this one. The normal, sharp state is
  the same lens as US5764425A/embodiment-7, so it has no second file.
- The light is deliberately not brought to a point: the spherical error makes the soft picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
