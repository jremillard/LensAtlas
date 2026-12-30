# Illuminator of an upright reflected light microscope, bright field

- lens: US4232937A/bright-field
- source: US4232937A
- example: Bright field, in the table of text.md
- type: microscope condenser
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The lenses that bring the light of the lamp to the objective of a microscope for opaque things, by
American Optical. Two lenses collect the light of the filament, one of them aspheric. Two more
lenses make a picture of the filament near the back of the objective. For dark field, two further
lenses are switched in, and the light passes outside the objective. From the patent "Bright
field-dark field illumination system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object is the filament of the lamp.

## System

- Object at a distance of 8 from surface 1.
- Stop: 4 behind surface 6, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.3
  at the object for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.448 | 4.5 | 1.523 / 58.6 | lens I |
| 2 | -9.269 | 0.1 | air |  |
| 3 | 40.643 | 5 | 1.523 / 58.6 | lens II |
| 4 | -16.726 | 65.06 | air | asphere |
| 5 | 30.28 | 4 | 1.523 / 58.6 | lens III |
| 6 | -30.28 | 102.01 | air | diaphragms of the aperture and the field stand behind it |
| 7 | 52.78 | 2.5 | 1.785 / 25.7 | lens IV |
| 8 | 22.736 | 7 | 1.548 / 45.8 |  |
| 9 | -33.268 | 92.64 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | 1.0181E-04 | -3.4136E-07 | 3.107E-08 | -2.9372E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the picture of the filament from the last surface |  | 92.64 | mm | 0.9 | printed | table: S7 + S8 + S14 + S15, the way to the shoulder of the objective; the text puts the picture near it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- S8 changes from 61.00 to 75.50 mm when the objective is focused. The shortest is used here. The
  text says that the place of the picture is not critical.
- The mirror between the last lens and the objective is left out.
- The formula of the asphere is an image in the text. Read as usual, with d, e, f, g as the terms of
  4th to 10th order and k = -1, it brings the rays of the lamp together up to a numerical aperture
  of 0.3. Without the terms they miss by 10 mm.
- The table for the dark field has two more lenses. With R13 = -115.723 (printed without a minus
  sign) they give a picture of the filament 93 mm behind the last lens, printed are 87 mm to the
  shoulder of the objective. It is not entered here.
- Stop: behind lens III the light passes first the aperture diaphragm and then the field diaphragm
  (text). The table prints the spaces S4 = 4.00, S5 = 54.00 and S6 = 44.01 there, which are added
  in the table here. So the aperture diaphragm stands 4.00 mm and the field diaphragm 58.00 mm
  behind surface 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
