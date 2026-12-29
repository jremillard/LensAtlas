# Microscope objective, 17 elements, 3.33 mm, NA 1.42

- lens: US12498553B2/example-2
- source: US12498553B2
- example: Example 2
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 1.42
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
optical system, and microscope device". It has 17 elements with spherical surfaces only. The focal
length is 3.33 mm, the numerical aperture on the side of the specimen 1.42. The printed
magnification is 60. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.4572.
- Field: image heights up to 0.2083.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.482 | 6.5 | 1.8545 / 25.15 | element 1, patent surface 29 |
| 2 | 44.29 | 4.84 | 1.9165 / 31.6 | element 2, patent surface 28 |
| 3 | 4.692 | 3.11 | air | patent surface 27 |
| 4 | -3.629 | 3.15 | 1.8548 / 24.8 | element 3, patent surface 26 |
| 5 | 11.102 | 5.77 | 1.8503 / 32.35 | element 4, patent surface 25 |
| 6 | -7.95 | 0.2 | air | patent surface 24 |
| 7 | -22.698 | 0.92 | 1.816 / 46.62 | element 5, patent surface 23 |
| 8 | 18.436 | 4.77 | 1.4388 / 94.94 | element 6, patent surface 22 |
| 9 | -7.928 | 0.91 | 1.6127 / 44.46 | element 7, patent surface 21 |
| 10 | -17.265 | 0.2 | air | patent surface 20 |
| 11 | 36.566 | 1.3 | 1.6638 / 27.35 | element 8, patent surface 19 |
| 12 | 63.109 | 0.2 | air | patent surface 18 |
| 13 | 49.451 | 5.8 | 1.5691 / 71.34 | element 9, patent surface 17 |
| 14 | -9.501 | 0.9 | 1.788 / 47.37 | element 10, patent surface 16 |
| 15 | -21.27 | 0.2 | air | patent surface 15 |
| 16 | 12.884 | 8.64 | 1.4339 / 95.25 | element 11, patent surface 14 |
| 17 | -15.062 | 0.9 | 1.6541 / 39.68 | element 12, patent surface 13 |
| 18 | 39.599 | 0.2 | air | patent surface 12 |
| 19 | 11.149 | 6.84 | 1.4388 / 94.94 | element 13, patent surface 11 |
| 20 | -17.298 | 0.93 | 1.6127 / 44.46 | element 14, patent surface 10 |
| 21 | -80 | 0.2 | air | patent surface 9 |
| 22 | 13.1 | 2.73 | 1.5932 / 67.9 | element 15, patent surface 8 |
| 23 | 53.55 | 0.2 | air | patent surface 7 |
| 24 | 3.49 | 3.98 | 1.9538 / 32.33 | element 16, patent surface 6 |
| 25 | 1.801 | 0.48 | 1.5182 / 58.9 | element 17, patent surface 5 |
| 26 | infinity | 0.05 | 1.5148 / 40.31 | patent surface 4 |
| 27 | infinity | 0.17 | 1.5244 / 54.28 | patent surface 3 |
| 28 | infinity | 0.1 | 1.5148 / 40.31 | patent surface 2 |
| 29 | infinity | -0.0031 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.15 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.42 gives an RMS wavefront error of 0.045
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  60, and the light is traced backwards here.
