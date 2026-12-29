# Microscope objective, 17 elements, 3.33 mm, NA 1.3

- lens: US12693507B2/table-3
- source: US12693507B2
- example: Table 3
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
optical system, and microscope device". It has 17 elements with spherical surfaces only. The focal
length is 3.33 mm, the numerical aperture on the side of the specimen 1.3. The printed magnification
is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.658.
- Field: image heights up to 0.2083.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.575 | 5 | 1.8548 / 24.8 | element 1, patent surface 30 |
| 2 | -11.123 | 1 | 1.7558 / 24.71 | element 2, patent surface 29 |
| 3 | 9.741 | 0.4 | air | patent surface 28 |
| 4 | 20 | 0.9 | 1.7 / 48.1 | element 3, patent surface 27 |
| 5 | 5.314 | 2.82 | air | patent surface 26 |
| 6 | -3.661 | 6.84 | 1.8503 / 32.35 | element 4, patent surface 25 |
| 7 | -50.673 | 4.32 | 1.4343 / 94.77 | element 5, patent surface 24 |
| 8 | -7.227 | 0.2 | air | patent surface 23 |
| 9 | -31.936 | 1 | 1.7321 / 46.18 | element 6, patent surface 22 |
| 10 | 18.502 | 4.11 | 1.4343 / 94.77 | element 7, patent surface 21 |
| 11 | -19.684 | 0.9 | air | patent surface 20 |
| 12 | 19.992 | 7.56 | 1.4339 / 95.25 | element 8, patent surface 19 |
| 13 | -10.837 | 1 | 1.7432 / 49.26 | element 9, patent surface 18 |
| 14 | -32.209 | 0.2 | air | patent surface 17 |
| 15 | 82.523 | 2.24 | 1.795 / 28.69 | element 10, patent surface 16 |
| 16 | -150 | 0.2 | air | patent surface 15 |
| 17 | 14.842 | 7.79 | 1.4339 / 95.25 | element 11, patent surface 14 |
| 18 | -20.427 | 0.6 | 1.673 / 38.26 | element 12, patent surface 13 |
| 19 | 42.665 | 0.2 | air | patent surface 12 |
| 20 | 14.801 | 7.56 | 1.4978 / 82.57 | element 13, patent surface 11 |
| 21 | -14.586 | 0.95 | 1.553 / 55.07 | element 14, patent surface 10 |
| 22 | -52.128 | 0.2 | air | patent surface 9 |
| 23 | 6.865 | 3.35 | 1.4978 / 82.57 | element 15, patent surface 8 |
| 24 | 9.331 | 0.15 | air | patent surface 7 |
| 25 | 3.764 | 3.57 | 1.9538 / 32.33 | element 16, patent surface 6 |
| 26 | 1.981 | 0.7 | 1.4585 / 67.85 | element 17, patent surface 5 |
| 27 | infinity | 0.1 | 1.3985 / 51.24 | patent surface 4 |
| 28 | infinity | 0.17 | 1.5244 / 54.28 | patent surface 3 |
| 29 | infinity | 0.23 | 1.3985 / 51.24 | patent surface 2 |
| 30 | infinity | -0.00485 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.33 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.3 gives an RMS wavefront error of 0.052
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  60, and the light is traced backwards here.
