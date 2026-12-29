# Collimator for a laser diode with a cemented pair in front, NA 0.4, by Asahi Kogaku

- lens: US5491587A/embodiment-14
- source: US5491587A
- example: Embodiment 14, Table 26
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
| 2 | -6 | 1 | 1.73166 | SFS53 |
| 3 | infinity | 0.1 | air |  |
| 4 | 3.596 | 3.5 | 1.43107 | CaFK95, asphere |
| 5 | -6.507 | 4.24 | air | asphere |

The material column is the index at 780 nm. The remarks have the names of the glasses from the
table.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.217 | -1.819E-03 | -1.488E-04 | -5.707E-06 | -1.425E-06 |
| 5 | 0 | 2.314E-03 | -4.51E-04 | 1.565E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | table header |
| bf | back focal length |  | 4.24 | mm | 0.02 | printed | fb in the table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints A8 of surface 4 = 5.707e-06. With this sign the light on the axis is
  spread by three to five wavelengths. With the other sign the path difference is below 0.01
  wavelengths, so it is changed here. A minus sign was lost or added in printing.
- The table was read by an AI from the text of the patent and traced before it was taken.
