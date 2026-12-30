# Projection lens for film, f = 1, F/5.7, master lens of an anamorphic system

- lens: US5648871A/master-lens-1
- source: US5648871A
- example: master lens system of numerical value embodiment 1, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 5.7
- half_field_deg: 17.7
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that projects a film picture onto a screen, by Canon. It is the "master lens" behind an
attachment that stretches a squeezed picture to its full width again. The attachment, which has
cylinder lenses and stands at an angle of 9 degrees, is not part of this table. The lengths are for
a focal length of 1 mm. The table runs from the screen to the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2195 | 0.0247 | 1.81265 / 25.4 |  |
| 2 | 0.5937 | 0.0794 | 1.51825 / 64.1 |  |
| 3 | -1.4929 | 0.0015 | air |  |
| 4 | 0.5616 | 0.0448 | 1.51825 / 64.1 |  |
| 5 | 6.6781 | 0.0314 | air |  |
| 6 | 4.2353 | 0.016 | 1.77621 / 49.6 |  |
| 7 | 0.4518 | 0.0488 | air |  |
| 8 | -0.5076 | 0.016 | 1.77621 / 49.6 |  |
| 9 | 0.3485 | 0.0457 | 1.85501 / 23.9 |  |
| 10 | 6.3524 | 0.2932 | air |  |
| 11 | infinity | 0.0073 | air | stop |
| 12 | 1.6751 | 0.0215 | 1.69979 / 55.5 |  |
| 13 | -8.001 | 0.0015 | air |  |
| 14 | 0.4665 | 0.0307 | 1.71615 / 53.8 |  |
| 15 | 1.3164 | 0.0817 | air |  |
| 16 | -0.7268 | 0.1169 | 1.73429 / 28.5 |  |
| 17 | 0.7269 | 0.0191 | air |  |
| 18 | -585.5295 | 0.0304 | 1.71615 / 53.8 |  |
| 19 | -0.7369 | 0.0015 | air |  |
| 20 | 1.8553 | 0.0377 | 1.71615 / 53.8 |  |
| 21 | -0.9421 | 1.330401 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | numerical value embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.51825 is the glass with 1.51633 at the
  d line.
- **Doubtful value** `f` (calculated 0.992645): all lengths are scaled to a focal length of 1. The
  lens is sharp as printed, and no single changed digit gives the missing 0.7 % and a sharper image,
  so nothing is changed.
