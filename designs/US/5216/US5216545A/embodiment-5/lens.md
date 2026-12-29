# Microscope objective, 6 elements, 1.857 mm, NA 0.9

- lens: US5216545A/embodiment-5
- source: US5216545A
- example: Embodiment 5
- type: microscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.857
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 6 elements and 3 aspheric surfaces. The focal length is 1.857 mm, the numerical
aperture on the side of the specimen 0.9.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.3426.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.5511 | 0.82 | 1.7725 / 49.66 | element 1, asphere, patent surface 10 |
| 2 | 5.7858 | 2.7769 | 1.50137 / 56.4 | element 2, patent surface 9 |
| 3 | -5.5745 | 1.5989 | air | asphere, patent surface 8 |
| 4 | 2.5871 | 3.31 | 1.456 / 90.31 | element 3, asphere, patent surface 7 |
| 5 | -2.5034 | 0.48 | 1.74 / 28.29 | element 4, patent surface 6 |
| 6 | 12.637 | 0.11 | air | patent surface 5 |
| 7 | 2.4527 | 1.24 | 1.883 / 40.78 | element 5, patent surface 4 |
| 8 | 4.1829 | 0.289 | air | patent surface 3 |
| 9 | 1.135 | 1.09 | 1.883 / 40.78 | element 6, patent surface 2 |
| 10 | 1.3109 | 0.1644 | air | patent surface 1 |
| 11 | infinity | 0.09316 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -0.0099651 | -0.0012868 | 0.00037135 | -9.5746E-05 |
| 3 | 0 | -0.016471 | 0.0017368 | -0.00017202 | 2.9363E-06 |
| 4 | 0 | -0.01297 | 0.00094362 | -3.0162E-05 | -1.2043E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.857 | mm | 0.00743 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image height of 10.5, but no magnification.
