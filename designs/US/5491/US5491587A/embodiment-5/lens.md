# Objective lens for optical discs with a cemented pair in front, NA 0.55, by Asahi Kogaku

- lens: US5491587A/embodiment-5
- source: US5491587A
- example: Embodiment 5, Table 10
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.641.
- Half field: 1.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.64 | 0.8 | 1.78565 | SFL6 |
| 2 | 3.894 | 1.75 | 1.61139 | PSK02 |
| 3 | -5 | 0.05 | air |  |
| 4 | 2.352 | 2.3 | 1.48479 | asphere |
| 5 | -7.269 | 1.937 | air | asphere |
| 6 | infinity | 1.2 | 1.51072 | cover of the disc, BK7 |
| 7 | infinity | 0 | air |  |

The material column is the index at 780 nm. The remarks have the names of the glasses from the
table.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.7522 | 1.876E-03 | -1.244E-05 | 2.321E-05 | -7.525E-06 |
| 5 | 0 | 5.351E-03 | -8.424E-04 | 5.166E-05 | -7.905E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints A8 of surface 4 = -2.321e-05. With this sign the light on the axis is
  spread by three to five wavelengths. With the other sign the path difference is below 0.05
  wavelengths, so it is changed here. A minus sign was lost or added in printing.
- Misprint: A6 of surface 4 is printed as -01244 x 10^-4. The decimal point is missing, so -0.1244
  is used.
- Cover of the disc: the patent says that it is BK7 but not how thick it is. The usual 1.2 mm of a
  compact disc is used, with the index 1.51072 of BK7 at 780 nm from the tables of the other
  embodiments. With it the light comes to a focus at the printed working distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
