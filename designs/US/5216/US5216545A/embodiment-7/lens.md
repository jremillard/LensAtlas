# Microscope objective, 4 elements, 1.922 mm, NA 1.234

- lens: US5216545A/embodiment-7
- source: US5216545A
- example: Embodiment 7
- type: microscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.922
- numerical_aperture: 1.234
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 4 elements and 2 aspheric surfaces. The focal length is 1.922 mm, the numerical
aperture on the side of the specimen 1.234. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.7435.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.322 | 2.15 | 1.497 / 81.61 | element 1, patent surface 7 |
| 2 | -3.0602 | 1.41 | 1.74 / 31.7 | element 2, asphere, patent surface 6 |
| 3 | 347.1101 | 2.3251 | air | patent surface 5 |
| 4 | 2.705 | 1.53 | 1.6425 / 58.37 | element 3, asphere, patent surface 4 |
| 5 | -10.2978 | 0.08 | air | patent surface 3 |
| 6 | 0.8702 | 1.0578 | 1.51633 / 64.15 | element 4, patent surface 2 |
| 7 | infinity | 0.1755 | air | patent surface 1 |
| 8 | infinity | 0.03283 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 0.0040712 | 0.00076758 | -0.00016146 | 1.7238E-05 |
| 4 | 0 | -0.0053103 | -0.00144 | 0.00026935 | -4.411E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.922 | mm | 0.00769 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image height of 10.5, but no magnification.
