# Copier lens tube of four plastic lenses, F/9.8, embodiment 2

- lens: US4448499A/embodiment-2
- source: US4448499A
- example: Embodiment 2, Table 2, in text.md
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
four lenses are the same plano-convex lens of acrylic plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 51.761 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.05102.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.4914 / 57.8 |  |
| 2 | -15.088 | 28 | air |  |
| 3 | 15.088 | 3 | 1.4914 / 57.8 |  |
| 4 | infinity | 32 | air |  |
| 5 | infinity | 3 | 1.4914 / 57.8 |  |
| 6 | -15.088 | 28 | air |  |
| 7 | 15.088 | 3 | 1.4914 / 57.8 |  |
| 8 | infinity | 51.761 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text, upright picture in natural size |
| image | image distance from the last surface |  | 51.761 | mm | 0.05 | printed | table 2: L minus the other distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The image distance is not; it is the same as the object distance,
  because the system is symmetrical.
- Total length from original to copy: printed as L, compared here.
- Elements: the patent makes one lens pair as a unit and puts many units side by side. Only one unit
  is listed here.
- The aperture is the printed effective F-number 9.8. The first two lenses make a picture with the
  magnification -0.55 between the pairs; the table gives this value.
- The table was read by an AI from the text of the patent and traced before it was taken.
