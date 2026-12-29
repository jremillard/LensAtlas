# Microscope objective, 3 elements, 4.597 mm, NA 0.65

- lens: US5216545A/embodiment-10
- source: US5216545A
- example: Embodiment 10
- type: microscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.597
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 3 elements and 2 aspheric surfaces. The focal length is 4.597 mm, the numerical
aperture on the side of the specimen 0.65.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.9761.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7008 | 3 | 1.456 / 90.31 | element 1, asphere, patent surface 5 |
| 2 | -6.6292 | 0.9 | 1.84666 / 23.78 | element 2, patent surface 4 |
| 3 | -14.6434 | 2.2139 | air | patent surface 3 |
| 4 | 3.5548 | 4.0289 | 1.755 / 52.33 | element 3, asphere, patent surface 2 |
| 5 | -59.7239 | 0.7022 | air | patent surface 1 |
| 6 | infinity | -0.00316 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.6297E-05 | -0.00015957 | 2.1248E-05 | -9.3051E-07 |
| 4 | 0 | -0.0015604 | 0.00094403 | -0.00031243 | 2.8655E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.597 | mm | 0.0184 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image height of 10.5, but no magnification.
