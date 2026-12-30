# Eyepiece for a head-mounted display, 29 mm, FIG. 4

- lens: US6903875B2/example-3
- source: US6903875B2
- example: Tables 8 to 10, in text.md
- type: headset eyepiece
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 29.0
- wavelength_um: 0.54607
- reading: AI

## Description

A plastic eyepiece by Carl Zeiss for a small display in front of the eye. A negative lens stands at
the display, then a positive lens, a prism that turns the light, and a positive lens at the eye. The
two lenses at the prism are the same part, both the same way round. Both carry grooves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.07 nm, calculated from the printed index and Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive terms C2, C4, C6 are the light path in mm that the grooves add: C2 y² + C4 y⁴ + C6
  y⁶, with y in mm. A negative C2 focuses. The refraction-only focal length of this table is
  therefore different.

## System

- Object at infinity.
- Stop: 15.4 in front of surface 1.
- Entrance pupil diameter 8.
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness. It is the display.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.25355 | 4.5 | 1.4938 | F9, asphere |
| 2 | -175.49822 | 2.467 | air | F8 |
| 3 | infinity | 10 | 1.4938 | F7 |
| 4 | infinity | 10 | 1.4938 | F6 |
| 5 | infinity | 2.467 | air | F5 |
| 6 | 18.25355 | 4.5 | 1.4938 | F4, asphere |
| 7 | -175.49822 | 2.43 | air | F3 |
| 8 | -14.16909 | 2 | 1.5971 | F2 |
| 9 | 40.79614 | 2.5 | air | F1, asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.35894E-05 | -1.72391E-08 | -9.5324E-11 |
| 6 | 0 | -1.35894E-05 | -1.72391E-08 | -9.5324E-11 |
| 9 | 0 | 5.24123E-05 | -1.34643E-06 | -1.3127E-08 |

Diffractive terms, in mm of light path at 0.54607 µm:

| surface | C2 |
|---|---|
| 2 | -0.00063237 |
| 7 | -0.00063237 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the display |  | 2.5 | mm | 0.05 | printed | Tables 8 to 10, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts from the display to the eye (F1, F2 …). Here the table goes from the eye to the
  display, so the order and all signs are turned around. The remarks give the number of the patent.
- The two prism halves turn the light by 90 degrees; here the path is straight.
- Ray trace: the focal length is 29.000 mm in all five examples of the patent, and parallel light
  from the eye comes together 0.033 mm from the display.
- The pupil of 8 mm and the field of 25 degrees are told for the invention as a whole.
- The table was read by an AI from the text of the patent and traced before it was taken.
