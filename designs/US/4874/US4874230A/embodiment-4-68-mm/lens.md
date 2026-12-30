# Zoom lens, 7 elements, 68 mm, f/5.66

- lens: US4874230A/embodiment-4-68-mm
- source: US4874230A
- example: Embodiment 4, zoom position 68 mm in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68
- f_number: 5.66
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens with a variable power lens
element". It has 7 elements and 1 aspheric surface. The focal length is 68 mm at f/5.66, with a half
field of 17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.941 | 2.6 | 1.7725 / 49.6 | element 1 |
| 2 | 32.626 | 0.9 | air |  |
| 3 | -36.6 | 1 | 1.76182 / 26.6 | element 2 |
| 4 | -132.717 | 2.19 | air |  |
| 5 | 18.05 | 1 | 1.76182 / 26.6 | element 3 |
| 6 | 14.093 | 1 | air |  |
| 7 | -41.95 | 1.12 | 1.7725 / 49.6 | element 4 |
| 8 | -24.847 | 0.6 | air |  |
| 9 | infinity | 1.49 | air | stop |
| 10 | 38.57 | 2 | 1.4059 / 52.5 | element 5 |
| 11 | infinity | 1.7 | 1.84666 / 23.9 | element 6 |
| 12 | -626.303 | 18.14 | air |  |
| 13 | -13.048 | 1.6 | 1.6583 / 57.3 | element 7 |
| 14 | infinity | 21.05567 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 14 | 0 | -1.53291E-02 | -4.72638E-05 | 3.27066E-07 | -2.08236E-09 | 3.52689E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68 | mm | 0.272 | printed | Embodiment 4, zoom position 68 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 belongs to a lens of soft material whose surface is pressed into another curvature.
  That is how this lens zooms, so each zoom position is a lens of its own here.
- The patent gives R of surface 14 and a term with the second power of the distance (A). Both
  together make the curvature on the axis.
- The equation of the asphere is only a picture in the text. A to E are taken as the terms of order
  2, 4, 6, 8 and 10 and A' to D' as those of order 3, 5, 7 and 9, as Canon uses these letters. A of
  order 2 is proved by the three printed focal lengths.
- The text prints N2 = 1.78182 with ν2 = 26.6. It is 1.76182, the same glass as element 3: with it
  all three focal lengths follow within 0.03 %, as printed they are 2 to 4 % too long.
- The table was read by an AI from the text of the patent and traced before it was taken.
