# Wide-field microscope eyepiece with its imaging lens, 21.578 mm, 80 degrees

- lens: US5959782A/embodiment-5
- source: US5959782A
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 5.99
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
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 30 mm
  for drawings.
- Half field: 5.99 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.3759 | 5 | 1.51633 / 64.15 |  |
| 2 | -78.3175 | 2.5 | 1.64769 / 33.79 |  |
| 3 | -290.3286 | 61.4748 | air |  |
| 4 | infinity | 59 | 1.56883 / 56.33 |  |
| 5 | infinity | 1 | air |  |
| 6 | infinity | 62 | 1.56883 / 56.33 |  |
| 7 | infinity | 1.35 | air |  |
| 8 | 38.1133 | 4.8058 | 1.78472 / 25.68 |  |
| 9 | 28120 | 2.5 | 1.56384 / 60.67 |  |
| 10 | 20 | 31.4509 | air |  |
| 11 | -26.1967 | 7 | 1.77250 / 49.60 |  |
| 12 | -23.8861 | 0.5 | air |  |
| 13 | 233.9115 | 5 | 1.52542 / 55.78 | asphere |
| 14 | -105.11 | 0.5 | air |  |
| 15 | 38.6426 | 3 | 1.76182 / 26.52 |  |
| 16 | 23.2128 | 13 | 1.60311 / 60.68 |  |
| 17 | 818.653 | 0.5 | air |  |
| 18 | 27.2355 | 8 | 1.77250 / 49.60 |  |
| 19 | 90.9036 | 17.5 | air |  |
| 20 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 13 | 0 | -5.0983E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 8 to 19 |  | 21.578 | mm | 0.043 | printed | head of the table |
| f_rear | focal length of the part behind the first picture, surfaces 11 to 19 |  | 22.03 | mm | 0.044 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the imaging lens behind the objective, surfaces 4 to 7 the glass path of the
  prisms, the eyepiece proper starts at surface 8.
- Field: the patent prints an apparent field of 80 degrees at the eye. Divided by the angular
  magnification of 7.99 (tangents) this is a half field of 5.99 degrees in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
