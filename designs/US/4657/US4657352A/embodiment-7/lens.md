# Lens for an optical disc or a laser diode, one aspheric element with a flat back, f = 3.955 mm, NA 0.55

- lens: US4657352A/embodiment-7
- source: US4657352A
- example: Embodiment 7
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.55
- wavelength_um: 0.83
- reading: AI

## Description

A single lens by Canon with one aspheric front and a flat back. It focuses parallel laser light
through a thin plate, the cover of a disc or the window of a laser diode.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.351.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.24994 | 2.95 | 1.82173 | asphere |
| 2 | infinity | 1.5275 | air |  |
| 3 | infinity | 1.2 | 1.48484 | cover plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.83728E-03 | -1.53942E-04 | -8.10898E-06 | -1.70551E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, printed as 3.995 |  | 3.955 | mm | 0.0158 | printed | table, two digits exchanged |
| bf | distance from the last surface to the focus, inside the plate: its thickness |  | 1.2 | mm | 0.0048 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 3.995. The table gives 3.955, and then the image lies exactly on
  the printed place, so two digits are exchanged.
- The focus lies on the back of the plate, so the last thickness is the plate itself.
- The numerical aperture is on the side of the focus. The entrance pupil diameter is twice the focal
  length times it.
- The odd terms are called A' to D' in the patent, the even ones B to E.
- The table was read by an AI from the text of the patent and traced before it was taken.
