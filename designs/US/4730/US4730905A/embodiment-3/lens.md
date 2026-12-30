# 10x eyepiece with gradient glass, embodiment 3

- lens: US4730905A/embodiment-3
- source: US4730905A
- example: Embodiment 3
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- half_field_deg: 23.253
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece with a cemented pair and two single lenses. All but the first are made of gradient
glass, which replaces the many lenses of a usual 10x eyepiece. From Olympus.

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
- Half field: 23.253 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8433 | air | stop |
| 2 | -0.3867 | 0.0974 | 1.78472 |  |
| 3 | -0.3949 | 0.1463 | gradient 1 |  |
| 4 | -0.4958 | 0.004 | air |  |
| 5 | 1.6099 | 0.0803 | gradient 2 |  |
| 6 | 3.7731 | 0.2212 | air |  |
| 7 | -35.5531 | 0.3807 | gradient 3 |  |
| 8 | 1.0774 | 0.7476818 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62096 | -1.125E+00 | -4.5947E-01 |
| 2 | 0.5876 | 1.618 | -7.9754E-01 | 2.9873E-01 |
| 3 | 0.5876 | 1.62041 | -9.548E-01 | 4.1995E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 3 |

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
