# Microscope objective, 6 elements, 8.374 mm, NA 0.46

- lens: US5216545A/embodiment-4
- source: US5216545A
- example: Embodiment 4
- type: microscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.374
- numerical_aperture: 0.46
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 8.374 mm, the numerical
aperture on the side of the specimen 0.46.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere). The patent prints no K. It
  measures the terms from a sphere, so K is 0.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.7041.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.9569 | 2.7 | 1.618 / 63.38 | element 1, asphere, patent surface 9 |
| 2 | -14.6711 | 1.31 | 1.744 / 44.73 | element 2, patent surface 8 |
| 3 | 147.5105 | 20.715 | air | patent surface 7 |
| 4 | 12.8008 | 3.2 | 1.618 / 63.38 | element 3, patent surface 6 |
| 5 | -9.7602 | 1.02 | 1.74 / 31.7 | element 4, patent surface 5 |
| 6 | 137.6139 | 0.1 | air | patent surface 4 |
| 7 | 5.8065 | 2.32 | 1.883 / 40.78 | element 5, patent surface 3 |
| 8 | infinity | 4.8975 | 1.7618 / 27.11 | element 6, patent surface 2 |
| 9 | 3.9653 | 1.895 | air | asphere, patent surface 1 |
| 10 | infinity | -0.307 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.5105E-05 | 2.4301E-07 | -8.8068E-09 | -9.8158E-11 |
| 9 | 0 | 0.012599 | 0.0033382 | -0.00081978 | 0.00086799 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.374 | mm | 0.0335 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image height of 10.5, but no magnification.
