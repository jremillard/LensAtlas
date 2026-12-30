# Rigid endoscope with relay lenses and eyepiece, 17 elements

- lens: US5005957A/embodiment-29
- source: US5005957A
- example: Embodiment 29, in text.md
- type: endoscope with relay lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.59
- half_field_deg: 40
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
- Entrance pupil diameter: 0.7807.
- Half field: 40 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7934 | 1 | 1.78471 / 25.71 | element 1 |
| 2 | 1.7137 | 1.2 | air | asphere |
| 3 | infinity | 6.7 | 1.8061 / 40.95 | prism that turns the view |
| 4 | infinity | 8 | 1.8061 / 40.95 | element 2 |
| 5 | -7.0241 | 2 | air |  |
| 6 | 9.4781 | 5 | 1.51633 / 64.15 | element 3 |
| 7 | -6.0129 | 1.5 | 1.84666 / 23.78 | element 4 |
| 8 | -95.6255 | 3 | air |  |
| 9 | 28.7313 | 5 | 1.51633 / 64.15 | element 5 |
| 10 | infinity | 13 | 1.51633 / 64.15 | element 6 |
| 11 | -40.998 | 44 | air |  |
| 12 | 34.0398 | 4.511 | 1.51112 / 60.48 | element 7 |
| 13 | -14.1661 | 2 | 1.7495 / 35.27 | element 8 |
| 14 | -34.5603 | 25.62 | air |  |
| 15 | infinity | 25.62 | air | stop |
| 16 | 34.5603 | 2 | 1.7495 / 35.27 | element 9 |
| 17 | 14.1661 | 4.511 | 1.51112 / 60.48 | element 10 |
| 18 | -34.0398 | 40.95 | air |  |
| 19 | 55.5131 | 22.3 | 1.51633 / 64.15 | element 11 |
| 20 | -55.5131 | 40.95 | air |  |
| 21 | 34.0398 | 4.511 | 1.51112 / 60.48 | element 12 |
| 22 | -14.1661 | 2 | 1.7495 / 35.27 | element 13 |
| 23 | -34.5603 | 51.24 | air |  |
| 24 | 34.5603 | 2 | 1.7495 / 35.27 | element 14 |
| 25 | 14.1661 | 4.511 | 1.51112 / 60.48 | element 15 |
| 26 | -34.0398 | 73.0902 | air |  |
| 27 | 57.406 | 1 | 1.80518 / 25.43 | element 16 |
| 28 | 16.325 | 4.5 | 1.66998 / 39.27 | element 17 |
| 29 | -21.962 | -994.8693 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.5766 | -2.0021E-03 | -3.5366E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 11 |  | 4.364 | mm | 0.0175 | printed | Embodiment 29 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d17 is missing in the table; 4.511 is used, as at the three other lenses of the same
  relay. r26 is printed as -34.0998; -34.0398 is used, as at the mirror-image surfaces 12, 18 and
  21. With both the picture for the eye stands 995 mm in front of the last lens, as in the sister
  embodiments.
- The patent prints P = 1 + K.
- The text and the drawings count this lens as embodiment 30, because embodiment 21 of the text has
  a drawing (FIG. 42) but no table.
- `f_objective` is the printed focal length. It belongs to the objective alone, but surfaces 1 to 11
  give 4.654. The patent does not say how it is meant, and all embodiments with an eyepiece differ
  in the same way.
- The last thickness is negative: the picture for the eye is virtual and stands in front of the last
  lens.
- The entrance pupil diameter is the printed focal length divided by the printed F-number, both of
  the objective.
- The image height is printed as 1.684. The first picture inside the tube is about twice as high in
  the trace, so another place is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
