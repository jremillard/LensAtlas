# Wynne-Dyson 1:1 lens for chip making, NA 0.30

- lens: US4171871A/table
- source: US4171871A
- example: Table, FIG. 9, in text.md
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: AI

## Description

A 1:1 projection lens for making chips, by IBM. Light from the mask goes through a glass block, a
group of cemented lenses and a second group whose back is a mirror, and the same way back to the
wafer. It is corrected for all colors from 365 to 546 nm. The block is cut into two prisms, so that
mask and wafer lie on different sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.39 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.3.
- Field: not given in the text.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | 1.55663 / 58.6 | glass block, folded into two prisms |
| 2 | sphere | infinity | 5 | 1.52241 / 59.4 |  |
| 3 | sphere | -20.41 | 4.3 | 1.60328 / 38.0 |  |
| 4 | sphere | -37.74 | 6.8 | 1.58304 / 59.4 |  |
| 5 | sphere | -37.88 | 70.2 | air |  |
| 6 | sphere | -108.57 | 8 | 1.55663 / 58.6 |  |
| 7 | sphere | -125.73 | 10.4 | 1.61989 / 36.3 |  |
| 8 | sphere | -125.05 | -10.4 | mirror | concave mirror on the back of the glass, stop |
| 9 | sphere | -125.73 | -8 | 1.55663 / 58.6 |  |
| 10 | sphere | -108.57 | -70.2 | air |  |
| 11 | sphere | -37.88 | -6.8 | 1.58304 / 59.4 |  |
| 12 | sphere | -37.74 | -4.3 | 1.60328 / 38.0 |  |
| 13 | sphere | -20.41 | -5 | 1.52241 / 59.4 |  |
| 14 | sphere | infinity | -20 | 1.55663 / 58.6 | glass block, folded into two prisms |
| 15 | sphere | infinity | -0.39 | air |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text, "unit magnification" |
| image | paraxial image from the last surface |  | -0.39 | mm | 0.03 | printed | table, D8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the light path once. The way back through the same surfaces is added here.
- The table does not say which distance is in air: 70.2 is, and the mirror R8 lies directly on the
  glass of lens 6. So the text describes it (a second element of two meniscus lenses between focus
  and mirror), and only so the image is sharp: 0.005 waves on the axis at NA 0.30, magnification
  -1.00000.
- All curves are hollow towards the mask. The table prints no signs.
- Stop: the patent does not name it. The mirror is the middle of the symmetric system, so it is
  taken as the stop.
- Aperture: 0.30 is the value that the text asks for to make lines of one micrometer.
- Field: calculated with the d line, the image is sharp to about 8 mm from the axis. In ultraviolet
  light it can be different.
- The table was read by an AI from the text of the patent and traced before it was taken.
