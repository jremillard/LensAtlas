# Soft-focus lens, embodiment 1, soft, front group alone, 73.486 mm, f/3.37

- lens: US5796530A/embodiment-1-soft-1
- source: US5796530A
- example: Embodiment 1, table 1, first soft-focus configuration in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 73.486
- f_number: 3.37
- half_field_deg: 13.45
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
- Half field: 13.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.0615 | 4.8412 | 1.62041 / 60.14 | element 1 |
| 2 | -91.0731 | 1.1686 | 1.80384 / 33.89 | element 2 |
| 3 | 99.1462 | 16.6938 | air |  |
| 4 | infinity | 50.7569 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.486 | mm | 0.294 | printed | Embodiment 1, table 1, first soft-focus configuration in text.md |
| bf | paraxial focus from the last surface |  | 50.7569 | mm | 0.02 | printed | Embodiment 1, table 1, first soft-focus configuration in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The other soft state of this lens is in the folder beside this one. The normal, sharp state is
  the same lens as US5764425A/embodiment-3, so it has no second file.
- The printed back focal length of 67.451 mm is counted from surface 3; the table gives 50.7569 mm
  behind the stop.
- The light is deliberately not brought to a point: the spherical error makes the soft picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
