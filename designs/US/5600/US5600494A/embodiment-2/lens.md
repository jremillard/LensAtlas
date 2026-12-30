# Optical disc lens, 4.5 mm, NA 0.45, made for a tilted disc

- lens: US5600494A/embodiment-2
- source: US5600494A
- example: Embodiment 2, table 4, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- half_field_deg: 0.4
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

A group of three glass lenses that focuses a laser through the cover of an optical disc, by Asahi
Kogaku (Pentax). The coma of the lens is removed without the disc and the spherical aberration with
it. So the lens may stand askew to the disc without much harm. From the patent "Objective lens
system of an optical disk device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser. The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.05.
- Half field: 0.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.625 | 1.1 | 1.78565 / 25.4 |  |
| 2 | 210.236 | 0.4 | air |  |
| 3 | -5.588 | 1.1 | 1.65947 / 32.1 |  |
| 4 | -12.197 | 0.05 | air |  |
| 5 | 4.385 | 1.5 | 1.78565 / 25.4 |  |
| 6 | -69.206 | 2.345 | air |  |
| 7 | infinity | 1.2 | 1.57346 / 29.9 | cover of the disc |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.018 | printed | head of the table |
| bf_lens | back focal length without the disc cover |  | 3.11 | mm | 0.012 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes at the d line are printed too.
- The back focal length of the lens alone, without the cover, is 3.107 mm in the table.
- The sines of the light at the disc and the errors of the sine condition are printed in tables of
  their own.
- The table was read by an AI from the text of the patent and traced before it was taken.
