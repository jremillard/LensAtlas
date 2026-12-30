# Rigid endoscope with relay lenses and eyepiece, 17 elements

- lens: US5005957A/embodiment-26
- source: US5005957A
- example: Embodiment 26, in text.md
- type: endoscope with relay lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.88
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: AI

## Description

A complete rigid endoscope by Olympus, from the front lens to the eyepiece. The objective makes a
small picture inside the tube, relay lenses hand it on, and a cemented doublet at the end shows it
to the eye as if it stood one meter away. A prism behind the front lens can turn the view. The front
lens is aspheric against distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 15.
- Entrance pupil diameter: 0.7566.
- Half field: 39.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3185 | 1 | 1.78471 / 25.71 | element 1, asphere |
| 2 | 1.9 | 0.9 | air |  |
| 3 | infinity | 6.7 | 1.8061 / 40.95 | prism that turns the view |
| 4 | infinity | 8.2 | 1.8061 / 40.95 | element 2 |
| 5 | -7.0109 | 2 | air |  |
| 6 | 11.8936 | 5 | 1.51633 / 64.15 | element 3 |
| 7 | -5.7154 | 1.5 | 1.84666 / 23.78 | element 4 |
| 8 | -28.9737 | 3 | air |  |
| 9 | 21.471 | 5 | 1.5168 / 64.14 | element 5 |
| 10 | infinity | 13 | 1.5168 / 64.14 | element 6 |
| 11 | -98.0103 | 44.0004 | air |  |
| 12 | 42.4824 | 4.511 | 1.51633 / 64.15 | element 7 |
| 13 | -15.1077 | 2 | 1.7495 / 35.27 | element 8 |
| 14 | -32.6979 | 25.62 | air |  |
| 15 | infinity | 25.62 | air | stop |
| 16 | 32.6979 | 2 | 1.7495 / 35.27 | element 9 |
| 17 | 15.1077 | 4.511 | 1.51633 / 64.15 | element 10 |
| 18 | -42.4824 | 40.95 | air |  |
| 19 | 53.3038 | 22.3 | 1.5168 / 64.14 | element 11 |
| 20 | -53.3038 | 40.95 | air |  |
| 21 | 42.4824 | 4.511 | 1.51633 / 64.15 | element 12 |
| 22 | -15.1077 | 2 | 1.7495 / 35.27 | element 13 |
| 23 | -32.6979 | 51.24 | air |  |
| 24 | 32.6979 | 2 | 1.7495 / 35.27 | element 14 |
| 25 | 15.1077 | 4.511 | 1.51633 / 64.15 | element 15 |
| 26 | -42.4824 | 73.8245 | air |  |
| 27 | 50.5778 | 1 | 1.80518 / 25.43 | element 16 |
| 28 | 15.8191 | 4.5 | 1.65128 / 38.25 | element 17 |
| 29 | -21.6085 | -995.0315 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -11 | 7.0425E-03 | -7.7432E-05 | 1.4068E-09 | -8.7328E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 11 |  | 4.449 | mm | 0.0178 | printed | Embodiment 26 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  1: A10). It is too small to matter.
- The patent prints P = 1 + K.
- The patent also prints a term L of -0.87E-28. It belongs to a very high power of the height and is
  far too small to matter, so it is left out.
- The text and the drawings count this lens as embodiment 27, because embodiment 21 of the text has
  a drawing (FIG. 42) but no table.
- `f_objective` is the printed focal length. It belongs to the objective alone, but surfaces 1 to 11
  give 4.566. The patent does not say how it is meant, and all embodiments with an eyepiece differ
  in the same way.
- The last thickness is negative: the picture for the eye is virtual and stands in front of the last
  lens.
- The entrance pupil diameter is the printed focal length divided by the printed F-number, both of
  the objective.
- The image height is printed as 1.699. The first picture inside the tube is about twice as high in
  the trace, so another place is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
