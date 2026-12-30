# Rigid endoscope with relay lenses and eyepiece, 17 elements

- lens: US5005957A/embodiment-25
- source: US5005957A
- example: Embodiment 25, in text.md
- type: endoscope with relay lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.69
- half_field_deg: 39.95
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
- Stop: surface 14.
- Entrance pupil diameter: 0.7193.
- Half field: 39.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.46 | 1 | 1.78471 / 25.71 | element 1, asphere |
| 2 | 2.7218 | 1.2 | air |  |
| 3 | infinity | 15 | 1.788 / 47.38 | prism that turns the view |
| 4 | -7.6691 | 0.2003 | air |  |
| 5 | 24.2126 | 4.5 | 1.60311 / 60.7 | element 3 |
| 6 | -5 | 1.483 | 1.84666 / 23.78 | element 4 |
| 7 | -18.693 | 5.61 | air |  |
| 8 | 12.2983 | 5 | 1.5168 / 64.14 | element 5 |
| 9 | infinity | 13 | 1.5168 / 64.14 | element 6 |
| 10 | -29.0938 | 43.9999 | air |  |
| 11 | 69.2137 | 4.511 | 1.5168 / 64.14 | element 7 |
| 12 | -14.3232 | 2 | 1.66446 / 35.81 | element 8 |
| 13 | -29.8775 | 25.62 | air |  |
| 14 | infinity | 25.62 | air | stop |
| 15 | 29.875 | 2 | 1.66446 / 35.81 | element 9 |
| 16 | 14.3232 | 4.511 | 1.5168 / 64.14 | element 10 |
| 17 | -69.2137 | 40.95 | air |  |
| 18 | 59.9772 | 22.3 | 1.5168 / 64.14 | element 11 |
| 19 | -59.9772 | 40.95 | air |  |
| 20 | 69.2137 | 4.511 | 1.5168 / 64.14 | element 12 |
| 21 | -14.3232 | 2 | 1.66446 / 35.81 | element 13 |
| 22 | -29.8775 | 51.24 | air |  |
| 23 | 29.875 | 2 | 1.66446 / 35.81 | element 14 |
| 24 | 14.3232 | 4.511 | 1.5168 / 64.14 | element 15 |
| 25 | -69.2137 | 73.5603 | air |  |
| 26 | 108.6187 | 1.9869 | 1.78472 / 25.71 | element 16 |
| 27 | 16.4237 | 4.5 | 1.66998 / 39.27 | element 17 |
| 28 | -19.312 | -995.6596 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -34.9147 | 3.8319E-03 | -7.736E-05 | 1.4079E-09 | -8.7328E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 10 |  | 4.093 | mm | 0.0164 | printed | Embodiment 25 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  1: A10). It is too small to matter.
- The patent prints P = 1 + K.
- The patent also prints a term L of -0.87E-28. It belongs to a very high power of the height and is
  far too small to matter, so it is left out.
- The text and the drawings count this lens as embodiment 26, because embodiment 21 of the text has
  a drawing (FIG. 42) but no table.
- `f_objective` is the printed focal length. It belongs to the objective alone, but surfaces 1 to 10
  give 4.443. The patent does not say how it is meant, and all embodiments with an eyepiece differ
  in the same way.
- The last thickness is negative: the picture for the eye is virtual and stands in front of the last
  lens.
- The entrance pupil diameter is the printed focal length divided by the printed F-number, both of
  the objective.
- The image height is printed as 2.603. The first picture inside the tube is about twice as high in
  the trace, so another place is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
