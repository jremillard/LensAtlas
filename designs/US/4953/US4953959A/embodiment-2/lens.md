# Laser disc lens, 2 elements, 4.3 mm, NA 0.5

- lens: US4953959A/embodiment-2
- source: US4953959A
- example: Embodiment 2
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- numerical_aperture: 0.5
- wavelength_um: 0.78
- reading: AI

## Description

A light lens for an optical disc player, by Olympus. A weak lens in front and one aspheric lens near
the disc are set apart, so that the center of gravity lies low in the holder.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength of 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.3.
- Field: not given in the text.
- Image plane: the back of the cover glass. The last thickness is what is left to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.0882 | 2 | 1.63552 | element 1 |
| 2 | -22.9313 | 1 | air |  |
| 3 | 2.462 | 2 | 1.48860 | element 2, asphere |
| 4 | -62.3391 | 1.972 | air |  |
| 5 | infinity | 1.2 | 1.553 | cover plate of the disc |
| 6 | infinity | -0.0003424143 | air |  |

Materials are indexes at 780 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.4598 | 3.8759E-04 | -1.6694E-05 | -6.7438E-06 | -7.2051E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0172 | printed | table of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conical constant p of the patent is 1 + K. The table above has K. With it the light comes to a
  point within 0.06 wavelengths.
- The working distance WD and the cover plate of the disc, 1.2 mm with index 1.553, are printed. The
  focus falls on the back of the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
