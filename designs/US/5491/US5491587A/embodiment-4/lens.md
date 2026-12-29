# Objective lens for optical discs with a cemented pair in front, NA 0.55, by Asahi Kogaku

- lens: US5491587A/embodiment-4
- source: US5491587A
- example: Embodiment 4, Table 8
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
| 1 | 12 | 0.9 | 1.78565 | SFL6 |
| 2 | 2.4 | 1.5 | 1.61139 | PSK02 |
| 3 | -32.3 | 0.05 | air |  |
| 4 | 2.091 | 2 | 1.48479 | asphere |
| 5 | -4.915 | 1.35 | air | asphere |
| 6 | infinity | 1.2 | 1.51072 | cover of the disc, BK7 |
| 7 | infinity | 0 | air |  |

The material column is the index at 780 nm. The remarks have the names of the glasses from the
table.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.6557 | 2.626E-03 | -1.8E-04 | 8.103E-05 | -4.767E-05 |
| 5 | -0.479 | 1.031E-02 | -2.77E-03 | 3.247E-04 | -2.01E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints A8 of surface 4 = -8.103e-05. With this sign the light on the axis is
  spread by three to five wavelengths. With the other sign the path difference is below 0.01
  wavelengths, so it is changed here. A minus sign was lost or added in printing.
- Cover of the disc: the patent says that it is BK7 but not how thick it is. The usual 1.2 mm of a
  compact disc is used, with the index 1.51072 of BK7 at 780 nm from the tables of the other
  embodiments. With it the light comes to a focus at the printed working distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
