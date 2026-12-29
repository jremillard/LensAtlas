# Microscope objective, 6 elements, 8.785 mm, NA 0.46

- lens: US5216545A/embodiment-2
- source: US5216545A
- example: Embodiment 2
- type: microscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.785
- numerical_aperture: 0.46
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 6 elements and 1 aspheric surface. The focal length is 8.785 mm, the numerical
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.0822.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.8542 | 2.7 | 1.60311 / 60.7 | element 1, patent surface 9 |
| 2 | -11.2306 | 1.31 | 1.7859 / 44.18 | element 2, patent surface 8 |
| 3 | -76.6325 | 22.1901 | air | patent surface 7 |
| 4 | 10.5455 | 3.2 | 1.497 / 81.61 | element 3, patent surface 6 |
| 5 | -10.7448 | 1.02 | 1.80518 / 25.43 | element 4, patent surface 5 |
| 6 | -22.4407 | 0.1 | air | patent surface 4 |
| 7 | 4.7134 | 2.32 | 1.883 / 40.78 | element 5, patent surface 3 |
| 8 | -36.6795 | 3.0209 | 1.80518 / 25.43 | element 6, patent surface 2 |
| 9 | 2.7369 | 1 | air | asphere, patent surface 1 |
| 10 | infinity | -0.32747 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 0.0091098 | 0.0026588 | 0.00019679 | 0.00018049 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.785 | mm | 0.0351 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image height of 10.5, but no magnification.
