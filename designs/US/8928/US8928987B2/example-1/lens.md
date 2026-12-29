# Microscope objective, 5 elements, 4.5 mm, NA 0.17

- lens: US8928987B2/example-1
- source: US8928987B2
- example: Example 1
- type: microscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.17
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Microscope objective lens". It has 5
elements and 10 aspheric surfaces. The focal length is 4.5 mm, the numerical aperture on the side of
the specimen 0.17.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.53.
- Field: image heights up to 0.28.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.74 | 0.7 | 1.5307 / 55.7 | element 1, asphere, patent surface 12 |
| 2 | -8.27 | 0.04 | air | asphere, patent surface 11 |
| 3 | 7.77 | 0.33 | 1.6349 / 23.9 | element 2, asphere, patent surface 10 |
| 4 | 2.01 | 0.63 | air | asphere, patent surface 9 |
| 5 | -2.82 | 0.55 | 1.5307 / 55.7 | element 3, asphere, patent surface 8 |
| 6 | -1.27 | 0.31 | air | asphere, patent surface 7 |
| 7 | -1.16 | 0.69 | 1.5307 / 55.7 | element 4, asphere, patent surface 6 |
| 8 | -1.08 | 0.55 | air | asphere, patent surface 5 |
| 9 | -1.58 | 0.41 | 1.5307 / 55.7 | element 5, asphere, patent surface 4 |
| 10 | 39.28 | 0.93 | air | asphere, patent surface 3 |
| 11 | infinity | 0.17 | 1.5163 / 64.1 | patent surface 2 |
| 12 | infinity | 0.0223 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.1539 | 0.02578 | 0.002236 | -0.0037672 | 0 |
| 2 | -5 | 0.013838 | 0.00057848 | -0.00041265 | 0 |
| 3 | 3.5929 | -0.034244 | 0.032268 | 0.0021329 | 0 |
| 4 | 1.5046 | -0.053763 | 0.029705 | 0.00069808 | 0 |
| 5 | 1.3514 | -0.017655 | 0.0033527 | 0 | 0 |
| 6 | -1.5753 | 0.041155 | -0.014678 | 0 | 0 |
| 7 | -0.86895 | 0.10585 | -0.017929 | -0.0016927 | 0 |
| 8 | -1.259 | 0.017655 | 0.002579 | 0 | 0 |
| 9 | -0.81764 | 0.077369 | -0.010338 | -0.00010829 | 9.8389E-05 |
| 10 | 15 | -0.015292 | 0.0026082 | -0.00069681 | 3.0641E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
