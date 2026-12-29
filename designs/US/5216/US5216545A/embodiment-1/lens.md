# Microscope objective, 4 elements, 26.15 mm, NA 0.13

- lens: US5216545A/embodiment-1
- source: US5216545A
- example: Embodiment 1
- type: microscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.15
- numerical_aperture: 0.13
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 4 elements and 1 aspheric surface. The focal length is 26.15 mm, the numerical
aperture on the side of the specimen 0.13.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.799.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.862 | 3 | 1.48749 / 70.15 | element 1, patent surface 6 |
| 2 | -21.9835 | 1.2 | 1.78472 / 25.71 | element 2, patent surface 5 |
| 3 | -116.5857 | 9.7926 | air | patent surface 4 |
| 4 | 23.5156 | 3 | 1.72 / 46.03 | element 3, asphere, patent surface 3 |
| 5 | -16.9161 | 10.2016 | 1.51728 / 69.56 | element 4, patent surface 2 |
| 6 | 5.6821 | 11.1497 | air | patent surface 1 |
| 7 | infinity | -6.42563 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -8.4862E-05 | -1.9214E-07 | -1.119E-08 | 1.7943E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.15 | mm | 0.105 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image height of 10.5, but no magnification.
