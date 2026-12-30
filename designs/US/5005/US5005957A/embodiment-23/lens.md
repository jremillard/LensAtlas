# Rigid endoscope with relay lenses and eyepiece, 17 elements

- lens: US5005957A/embodiment-23
- source: US5005957A
- example: Embodiment 23, in text.md
- type: endoscope with relay lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.69
- half_field_deg: 40.9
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
- Entrance pupil diameter: 0.761.
- Half field: 40.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.585 | 1 | 1.78471 / 25.71 | element 1, asphere |
| 2 | 1.904 | 1.2 | air |  |
| 3 | infinity | 6.7 | 1.8061 / 40.95 | prism that turns the view |
| 4 | infinity | 8 | 1.8061 / 40.95 | element 2 |
| 5 | -7.1302 | 2 | air |  |
| 6 | 9.1562 | 5 | 1.51633 / 64.15 | element 3 |
| 7 | -6.0314 | 1.5 | 1.84666 / 23.78 | element 4 |
| 8 | -95.7314 | 3 | air |  |
| 9 | 29.4333 | 5 | 1.5168 / 64.14 | element 5 |
| 10 | infinity | 13 | 1.5168 / 64.14 | element 6 |
| 11 | -40.9983 | 44.0005 | air |  |
| 12 | 38.1046 | 4.511 | 1.51633 / 64.15 | element 7 |
| 13 | -14.7435 | 2 | 1.7495 / 35.27 | element 8 |
| 14 | -34.038 | 25.62 | air |  |
| 15 | infinity | 25.62 | air | stop |
| 16 | 34.038 | 2 | 1.7495 / 35.27 | element 9 |
| 17 | 14.7435 | 4.511 | 1.51633 / 64.15 | element 10 |
| 18 | -38.1046 | 40.95 | air |  |
| 19 | 54.8163 | 22.3 | 1.5168 / 64.14 | element 11 |
| 20 | -54.8163 | 40.95 | air |  |
| 21 | 38.1046 | 4.511 | 1.51633 / 64.15 | element 12 |
| 22 | -14.7435 | 2 | 1.7495 / 35.27 | element 13 |
| 23 | -34.038 | 51.24 | air |  |
| 24 | 34.038 | 2 | 1.7495 / 35.27 | element 14 |
| 25 | 14.7435 | 4.511 | 1.51633 / 64.15 | element 15 |
| 26 | -38.1046 | 74.1754 | air |  |
| 27 | 54.5508 | 1 | 1.80518 / 25.43 | element 16 |
| 28 | 16.8816 | 4.5 | 1.65128 / 38.25 | element 17 |
| 29 | -22.0046 | -994.6027 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -8 | 6.2003E-03 | -7.7437E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 11 |  | 4.33 | mm | 0.0173 | printed | Embodiment 23 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- r27 is printed as 545508.0; 54.5508 is used. With it the picture for the eye stands 995 mm in
  front of the last lens, as in the sister embodiments.
- The patent prints P = 1 + K.
- The text and the drawings count this lens as embodiment 24, because embodiment 21 of the text has
  a drawing (FIG. 42) but no table.
- `f_objective` is the printed focal length. It belongs to the objective alone, but surfaces 1 to 11
  give 4.625. The patent does not say how it is meant, and all embodiments with an eyepiece differ
  in the same way.
- The last thickness is negative: the picture for the eye is virtual and stands in front of the last
  lens.
- The entrance pupil diameter is the printed focal length divided by the printed F-number, both of
  the objective.
- The image height is printed as 1.742. The first picture inside the tube is about twice as high in
  the trace, so another place is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
