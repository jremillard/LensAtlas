# Wide-field microscope eyepiece with its imaging lens, 23.17 mm, 80 degrees

- lens: US5959782A/embodiment-3
- source: US5959782A
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 5.74
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-field eyepiece by Olympus with an apparent field of 80 degrees, together with the imaging
lens and the prisms of the microscope tube in front of it. A negative group before the first picture
flattens the field, and one surface is aspheric. The light comes in parallel, forms a picture inside
the eyepiece and leaves nearly parallel for the eye. From the patent "Eyepiece system having wide
visual field".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Aperture: 6 mm diameter at the stop.
- Half field: 5.74 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.7692 | 10.567 | 1.51633 / 64.15 |  |
| 2 | -85.0851 | 3.8913 | 1.62004 / 36.26 |  |
| 3 | -1903.3425 | 31.774 | air |  |
| 4 | infinity | 72.675 | 1.56883 / 56.33 |  |
| 5 | infinity | 2.05 | air |  |
| 6 | infinity | 100.68 | 1.56883 / 56.33 |  |
| 7 | infinity | 1.5 | air |  |
| 8 | 164.2153 | 5.4696 | 1.80518 / 25.43 |  |
| 9 | -141.9611 | 2 | air |  |
| 10 | -71.6276 | 4.6492 | 1.51633 / 64.15 |  |
| 11 | 74.1632 | 22.9127 | air |  |
| 12 | infinity | 11.9123 | air | intermediate image |
| 13 | -69.3973 | 11.3834 | 1.53996 / 59.45 |  |
| 14 | -31.636 | 0.5 | air | asphere |
| 15 | 132.5091 | 16.2089 | 1.60311 / 60.68 |  |
| 16 | -24.837 | 4.0703 | 1.76182 / 26.52 |  |
| 17 | -54.3046 | 0.5 | air |  |
| 18 | 27.3079 | 10.0396 | 1.77250 / 49.60 |  |
| 19 | 101.1388 | 17.5 | air |  |
| 20 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 4.343E-06 | 3.33E-10 | 5.39E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 8 to 19 |  | 23.17 | mm | 0.046 | printed | head of the table |
| f_rear | focal length of the part behind the first picture, surfaces 12 to 19 |  | 24.067 | mm | 0.048 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the imaging lens behind the objective, surfaces 4 to 7 the glass path of the
  prisms, the eyepiece proper starts at surface 8.
- Field: the patent prints an apparent field of 80 degrees at the eye. Divided by the angular
  magnification of 8.34 (tangents) this is a half field of 5.74 degrees in front of surface 1.
- The light leaves with -2.2 dioptres, in all other embodiments with -1.0. A number of the imaging
  lens or of the glass path may be a misprint. The eyepiece itself fits the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
