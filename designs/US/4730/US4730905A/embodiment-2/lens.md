# 10x eyepiece with gradient glass, embodiment 2

- lens: US4730905A/embodiment-2
- source: US4730905A
- example: Embodiment 2
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- half_field_deg: 22.782
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece of only two single lenses. The one at the eye is made of gradient glass, which replaces
the many lenses of a usual 10x eyepiece. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 22.782 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.843 | air | stop |
| 2 | -3.1684 | 0.2227 | gradient 1 |  |
| 3 | -0.7685 | 0.4107 | air |  |
| 4 | 1.9983 | 0.1471 | 1.617 |  |
| 5 | -12.9618 | 0.6271646 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.66536 | -1.6282E-01 | 1.6E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1. The eyepiece magnifies 10 times, so the real
  focal length is about 25 mm.
- The table runs from the eye, as in the patent. Surface 1 is the eye point (printed EP), so the
  surface numbers are one higher than in the patent.
- The patent gives the indexes at one wavelength without naming it, and no dispersion for the
  gradient glass. The d line is assumed.
- The table was read by an AI from the text of the patent and traced before it was taken.
