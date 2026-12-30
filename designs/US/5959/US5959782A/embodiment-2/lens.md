# Wide-field microscope eyepiece with its imaging lens, 22.906 mm, 80 degrees

- lens: US5959782A/embodiment-2
- source: US5959782A
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 5.93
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
- Stop: surface 19.
- Aperture: 6 mm diameter at the stop.
- Half field: 5.93 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.0424 | 10.2571 | 1.51633 / 64.15 |  |
| 2 | -76.4366 | 3.5262 | 1.62004 / 36.26 |  |
| 3 | -272.3704 | 31.4642 | air |  |
| 4 | infinity | 72.675 | 1.56883 / 56.33 |  |
| 5 | infinity | 2.05 | air |  |
| 6 | infinity | 100.68 | 1.56883 / 56.33 |  |
| 7 | infinity | 1.5 | air |  |
| 8 | 164.2153 | 5.339 | 1.80518 / 25.43 |  |
| 9 | -85.4978 | 4.5831 | 1.51633 / 64.15 |  |
| 10 | 39.37 | 23.0312 | air |  |
| 11 | infinity | 11.9123 | air | intermediate image |
| 12 | -48.5353 | 11.0187 | 1.53996 / 59.45 |  |
| 13 | -28.3728 | 0.5 | air | asphere |
| 14 | 74.6549 | 4.6647 | 1.76182 / 26.52 |  |
| 15 | 30.984 | 16.8967 | 1.60311 / 60.68 |  |
| 16 | -71.4032 | 0.5 | air |  |
| 17 | 29.0223 | 10.0396 | 1.77250 / 49.60 |  |
| 18 | 101.1388 | 17.5 | air |  |
| 19 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 4.8343E-06 | 3.423E-10 | 5.4239E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 8 to 18 |  | 22.906 | mm | 0.046 | printed | head of the table |
| f_rear | focal length of the part behind the first picture, surfaces 11 to 18 |  | 24.683 | mm | 0.049 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the imaging lens behind the objective, surfaces 4 to 7 the glass path of the
  prisms, the eyepiece proper starts at surface 8.
- Field: the patent prints an apparent field of 80 degrees at the eye. Divided by the angular
  magnification of 8.08 (tangents) this is a half field of 5.93 degrees in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
