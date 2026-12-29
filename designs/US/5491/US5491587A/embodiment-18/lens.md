# Collimator for a laser diode with a cemented pair in front, NA 0.4, by Asahi Kogaku

- lens: US5491587A/embodiment-18
- source: US5491587A
- example: Embodiment 18, Table 32
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.0
- half_field_deg: 1.0
- numerical_aperture: 0.4
- wavelength_um: 0.78
- reading: AI

## Description

From the patent "Collimating lens for optical system using semiconductor laser" by Asahi Kogaku
(Pentax). A cemented pair with almost no power stands in front of one aspheric lens that does the
focusing. The pair removes the color error, so that the focus stays when the wavelength of the laser
diode jumps. This one makes the light of the laser diode parallel. It is drawn the other way round,
with parallel light coming in.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.8.
- Half field: 1.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.73145 | LaK011 |
| 2 | -4.6 | 1 | 1.73166 | SFS53 |
| 3 | infinity | 0.1 | air |  |
| 4 | 3.804 | 3.5 | 1.58252 | SK5, asphere |
| 5 | -28.382 | 3.97 | air | asphere |

The material column is the index at 780 nm. The remarks have the names of the glasses from the
table.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.098 | -8.706E-04 | -5.242E-05 | -6.444E-06 | 2.924E-07 |
| 5 | 0 | 1.911E-03 | -3.666E-04 | 4.334E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | table header |
| bf | back focal length |  | 3.97 | mm | 0.02 | printed | fb in the table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
