# Gradient-index disc lens with two aspheric surfaces, NA 0.47

- lens: US4772105A/embodiment-7
- source: US4772105A
- example: Embodiment 7
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- numerical_aperture: 0.47
- wavelength_um: 0.8
- reading: AI

## Description

A lens for optical disc players in one piece of gradient glass. Both surfaces are aspheric as well,
which leaves enough room between lens and disc and keeps the image sharp off the axis. The light
goes through the disc, which is part of the table. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints P = 1 + K; the table here has K.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.94.
- Field: image heights up to 0.0217.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.629 | 0.898 | gradient | asphere |
| 2 | -2.256 | 0.326 | air | working distance, asphere |
| 3 | infinity | 0.2609 | 1.58 | disc |

Materials are gradient glass (the table below) and the index alone.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.4071 | 7.9635E-02 | -9.3793E-02 |
| 2 | 10.196 | 1.0439E+00 | 2.2858E-01 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.8 | 1.63891 | 1.169E-01 | 3.7458E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are scaled so that the focal length is 1.
- The patent prints E1 (A4 of surface 1) as -0.079635. The minus sign must be a misprint: with it
  the light on the axis is off by more than one wave, without it by less than 1/200 wave. Embodiment
  8, a lens of nearly the same shape, has the plus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
