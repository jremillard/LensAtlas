# Camera lens, 2 elements, 32.221 mm, f/9

- lens: US5604639A/embodiment-2
- source: US5604639A
- example: Embodiment 2, table 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.221
- f_number: 9
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a single-use camera by Eastman Kodak, from the patent "Two-element optical system and
camera and method of making a camera". It has two thin plastic lenses, one of them with an aspheric
face, and is faster than f/11. The film is bent to match the curved picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, the smallest printed opening.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5740004665 | 1.5 | 1.492 / 57.4 | element 1, asphere |
| 2 | 4.6612 | 0.9 | air |  |
| 3 | infinity | 0.2 | air |  |
| 4 | 62.3957 | 1.3 | 1.492 / 57.4 | element 2 |
| 5 | -39.5408 | 27.68951 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.5986 | -1.1526E-03 | -2.6364E-05 | -5.084E-06 | -6.2251E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_546 | focal length | at 546 nm, where the plastic has the index 1.494 | 32.08 | mm | 0.0962 | printed | text, second embodiment |
| f_front_546 | focal length of the front element | at 546 nm, where the plastic has the index 1.494 | 74.06 | mm | 0.222 | printed | text, second embodiment |
| f_rear_546 | focal length of the rear element | at 546 nm, where the plastic has the index 1.494 | 49.22 | mm | 0.148 | printed | text, second embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop stands between the lenses or on one of their inner faces. The
  printed "clear apertures" are radii. The smallest, 3.08 mm, is that of the last surface, and the
  light at F/9 fills 3.04 mm there, so it is taken as the stop.
- The text prints a focal length of 32.08 mm, F/9 and a full field of 68 degrees. The three printed
  focal lengths are 0.4 percent shorter than those of the table with its index at the d line
  (1.492); with 1.494, the index of this plastic for green light (546 nm), all three fit.
- The film is bent to a cylinder with a radius of 120 mm.
- Surface 3 is a baffle.
- The table was read by an AI from the text of the patent and traced before it was taken.
