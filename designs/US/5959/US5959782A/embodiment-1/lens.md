# Wide-field microscope eyepiece with its imaging lens, 23.323 mm, 80 degrees

- lens: US5959782A/embodiment-1
- source: US5959782A
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 6.09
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
- Half field: 6.09 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.134 | 10.2575 | 1.51633 / 64.15 |  |
| 2 | -76.513 | 3.5274 | 1.62004 / 36.26 |  |
| 3 | -267.367 | 23.3723 | air |  |
| 4 | infinity | 76.57 | 1.56883 / 56.33 |  |
| 5 | infinity | 1 | air |  |
| 6 | infinity | 110.748 | 1.56883 / 56.33 |  |
| 7 | infinity | 1.5 | air |  |
| 8 | 184.821 | 5.3397 | 1.80518 / 25.43 |  |
| 9 | -79.457 | 4.5842 | 1.51633 / 64.15 |  |
| 10 | 39.37 | 23.0322 | air |  |
| 11 | infinity | 11.9133 | air | intermediate image |
| 12 | -81.9257 | 11.4015 | 1.49241 / 57.66 |  |
| 13 | -29.4032 | 0.5 | air | asphere |
| 14 | 81.9249 | 16.8972 | 1.60311 / 60.68 |  |
| 15 | -32.5702 | 4.6652 | 1.76182 / 26.52 |  |
| 16 | -65.098 | 0.5 | air |  |
| 17 | 31.5835 | 10.04 | 1.77250 / 49.60 |  |
| 18 | 101.004 | 17.5 | air |  |
| 19 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 5.1367E-06 | -2.8994E-09 | 3.5052E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 8 to 18 |  | 23.323 | mm | 0.047 | printed | head of the table, digits corrected |
| f_rear | focal length of the part behind the first picture, surfaces 11 to 18 |  | 25.3 | mm | 0.051 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 3 are the imaging lens behind the objective, surfaces 4 to 7 the glass path of the
  prisms, the eyepiece proper starts at surface 8.
- Field: the patent prints an apparent field of 80 degrees at the eye. Divided by the angular
  magnification of 7.87 (tangents) this is a half field of 6.09 degrees in front of surface 1.
- The patent prints f = 323.23. The table gives 23.323, and so does the printed f_2e/f = 2.399, so
  the digits are misplaced.
- The table was read by an AI from the text of the patent and traced before it was taken.
