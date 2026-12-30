# Soft-focus lens, embodiment 2, soft, front group alone, 75.522 mm, f/3.47

- lens: US5796530A/embodiment-2-soft-1
- source: US5796530A
- example: Embodiment 2, table 2, first soft-focus configuration in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.522
- f_number: 3.47
- half_field_deg: 13.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with a switch for soft pictures by Nikon, from the patent "Lens system with switchable
soft focus". This is the first soft state: the rear meniscus is taken out, and the front pair works
alone, with a shorter focal length and a strong spherical error that puts a glow around bright
points.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4784 | 5.1667 | 1.6228 / 57.03 | element 1 |
| 2 | -84.2205 | 1.1667 | 1.80384 / 33.89 | element 2 |
| 3 | 79.1257 | 16.6667 | air |  |
| 4 | infinity | 51.8804 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75.522 | mm | 0.302 | printed | Embodiment 2, table 2, first soft-focus configuration in text.md |
| bf | paraxial focus from the last surface |  | 51.8804 | mm | 0.02 | printed | Embodiment 2, table 2, first soft-focus configuration in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The other soft state of this lens is in the folder beside this one. The normal, sharp state is
  the same lens as US5764425A/embodiment-5, so it has no second file.
- The printed back focal length of 68.547 mm is counted from surface 3; the table gives 51.8804 mm
  behind the stop.
- The light is deliberately not brought to a point: the spherical error makes the soft picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
