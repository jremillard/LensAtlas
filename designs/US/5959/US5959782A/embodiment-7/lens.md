# Wide-field microscope eyepiece with its imaging lens, 21.729 mm, 80 degrees

- lens: US5959782A/embodiment-7
- source: US5959782A
- example: Embodiment 7, in text.md
- type: eyepiece
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 6.05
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
- Half field: 6.05 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.6023 | 5 | 1.51633 / 64.15 |  |
| 2 | -76.6162 | 2.5 | 1.63980 / 34.46 |  |
| 3 | -316.2649 | 61.207 | air |  |
| 4 | infinity | 59 | 1.56883 / 56.33 |  |
| 5 | infinity | 1 | air |  |
| 6 | infinity | 62 | 1.56883 / 56.33 |  |
| 7 | infinity | 1.35 | air |  |
| 8 | 40.0728 | 4.8058 | 1.78472 / 25.68 |  |
| 9 | -247.145 | 2.5 | 1.65160 / 58.55 |  |
| 10 | 23.9583 | 31.4509 | air |  |
| 11 | -23.9123 | 6 | 1.77250 / 49.60 |  |
| 12 | -24.178 | 0.5 | air |  |
| 13 | -1024.5037 | 6 | 1.52542 / 55.78 | asphere |
| 14 | -50.6901 | 0.5 | air |  |
| 15 | 37.7798 | 3 | 1.76182 / 26.52 |  |
| 16 | 23 | 13 | 1.60311 / 60.68 |  |
| 17 | -7274.6882 | 0.5 | air |  |
| 18 | 28.8221 | 8 | 1.77250 / 49.60 |  |
| 19 | 90.9036 | 17.5 | air |  |
| 20 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 13 | 0 | -4.6022E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 8 to 19 |  | 21.729 | mm | 0.043 | printed | head of the table |
| f_rear | focal length of the part behind the first picture, surfaces 11 to 19 |  | 22.166 | mm | 0.044 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the imaging lens behind the objective, surfaces 4 to 7 the glass path of the
  prisms, the eyepiece proper starts at surface 8.
- Field: the patent prints an apparent field of 80 degrees at the eye. Divided by the angular
  magnification of 7.92 (tangents) this is a half field of 6.05 degrees in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
