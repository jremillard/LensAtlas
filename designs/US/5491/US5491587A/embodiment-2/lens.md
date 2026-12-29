# Objective lens for optical discs with a cemented pair in front, NA 0.55, by Asahi Kogaku

- lens: US5491587A/embodiment-2
- source: US5491587A
- example: Embodiment 2, Table 4
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- half_field_deg: 1.7
- numerical_aperture: 0.55
- wavelength_um: 0.78
- reading: AI

## Description

From the patent "Collimating lens for optical system using semiconductor laser" by Asahi Kogaku
(Pentax). A cemented pair with almost no power stands in front of one aspheric lens that does the
focusing. The pair removes the color error, so that the focus stays when the wavelength of the laser
diode jumps. This one focuses the light on an optical disc through its cover.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.63.
- Half field: 1.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.155 | 1.4 | 1.68442 | LaK08 |
| 2 | -3.042 | 0.8 | 1.78565 | SFL6 |
| 3 | -13.31 | 0.05 | air |  |
| 4 | 2.032 | 2 | 1.43107 | CaFk95, asphere |
| 5 | -5.229 | 1.35 | air | asphere |
| 6 | infinity | 1.2 | 1.51072 | cover of the disc, BK7 |
| 7 | infinity | 0 | air |  |

The material column is the index at 780 nm. The remarks have the names of the glasses from the
table.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.6514 | 3.19E-03 | 7.43E-05 | 9.645E-05 | -2.868E-05 |
| 5 | -1.868 | 1.388E-02 | -3.22E-03 | 3.918E-04 | -2.037E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints A6 of surface 4 = -7.43e-05, A8 of surface 4 = -9.645e-05. With these
  signs the light on the axis is spread by three to five wavelengths. With the other sign of both
  numbers the path difference is below 0.01 wavelengths, so they are changed here. A minus sign was
  lost or added in printing.
- Cover of the disc: the patent says that it is BK7 but not how thick it is. The usual 1.2 mm of a
  compact disc is used, with the index 1.51072 of BK7 at 780 nm from the tables of the other
  embodiments. With it the light comes to a focus at the printed working distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
