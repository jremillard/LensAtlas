# Off-axis Schmidt camera with two mirrors, 330 mm, f/2

- lens: US5907442A/embodiment-1
- source: US5907442A
- example: Embodiment 1 in text.md
- type: mirror telescope
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 330
- f_number: 2
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera for looking at the ground or the sky from ultraviolet to infrared, by Canon. It is a
Schmidt camera made only of mirrors, so it has no color errors. The first mirror is almost flat and
carries the aspheric correction. The second is a sphere. Both have the same axis, and only a part
beside the axis is used, so the picture does not stand in the way of the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, field angle in deg, in y: 8.6, 10.5, 12.4.
- Image: surface 4, sphere with the radius 332.448.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop |
| 2 | even asphere | infinity | -631.46 | mirror | correction mirror |
| 3 | sphere | 660 | 330 | mirror | main mirror |
| 4 | sphere | 332.448 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.83352E-10 | 6.91595E-16 | 4.79209E-21 | 1.79065E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 330 | mm | 1.32 | printed | Numeric values of Embodiment 1 in text.md |
| bf | paraxial image from the last surface |  | 330 | mm | 0.5 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the middle of the picture lies 10.5 degrees beside the axis, and the picture reaches 1.9
  degrees to both sides of it.
- The picture lies on a sphere with the printed radius 332.448.
- The mirrors are cut from larger mirrors around the common axis. The patent does not print their
  outlines.
- The stop stands on the axis here, because the patent prints no shift. The real opening must stand
  beside the axis: otherwise the picture, 50 to 73 mm from the axis, lies in the light that runs to
  the main mirror. Rays traced through an opening whose middle is 60 to 110 mm to the other side
  (y = -60 to -110) miss the light and meet within about 0.01 mm (rms). With the opening on the
  axis it is 0.06 to 0.08 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
