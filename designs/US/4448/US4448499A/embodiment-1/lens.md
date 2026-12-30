# Copier lens tube of four plastic lenses, F/6.6, embodiment 1

- lens: US4448499A/embodiment-1
- source: US4448499A
- example: Embodiment 1, Table 1, in text.md
- type: array lens
- elements: 4
- surfaces: sphere
- materials: plastic
- configurations: 1
- object: finite
- magnification: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

One tube of a lens row for photocopiers, by Minolta. Two pairs of lenses, one behind the other, make
an upright picture in natural size. Many tubes side by side cover the whole width of the page. All
four lenses are of acrylic plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 19.648 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.075758.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.456 | 3 | 1.4914 / 57.8 |  |
| 2 | -10.456 | 8 | air |  |
| 3 | 6.4 | 3 | 1.4914 / 57.8 |  |
| 4 | infinity | 10 | air |  |
| 5 | infinity | 3 | 1.4914 / 57.8 |  |
| 6 | -6.4 | 8 | air |  |
| 7 | 10.456 | 3 | 1.4914 / 57.8 |  |
| 8 | -10.456 | 19.648 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text, upright picture in natural size |
| image | image distance from the last surface |  | 19.648 | mm | 0.05 | printed | table 1: L minus the other distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The image distance is not; it is the same as the object distance,
  because the system is symmetrical.
- Total length from original to copy: printed as L, compared here.
- Elements: the patent makes one lens pair as a unit and puts many units side by side. Only one unit
  is listed here.
- The spaces d5 to d7 are printed as d6 to d8.
- The aperture is the printed effective F-number 6.6. The first two lenses make a picture with the
  magnification -0.54 between the pairs; the table gives this value.
- The table was read by an AI from the text of the patent and traced before it was taken.
