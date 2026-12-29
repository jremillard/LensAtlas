# Stereo microscope objective, 7 elements, 49.98 mm

- lens: US4640586A/embodiment-5
- source: US4640586A
- example: Embodiment 5
- type: stereo microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.98
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd. from the patent "Objective for a
binocular stereomicroscope". It has 7 elements with spherical surfaces only. The focal length is
49.98 mm.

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
- Entrance pupil diameter 4.5.
- Field: image heights up to 8.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.374 | 6 | 1.72 / 43.7 | element 1, patent surface 12 |
| 2 | -149.6 | 7 | air | patent surface 11 |
| 3 | -29.424 | 4.6 | 1.71852 / 33.5 | element 2, patent surface 10 |
| 4 | 75.023 | 16.1 | 1.64769 / 33.8 | element 3, patent surface 9 |
| 5 | -35.162 | 0.2 | air | patent surface 8 |
| 6 | 64.058 | 12.2 | 1.497 / 81.6 | element 4, patent surface 7 |
| 7 | -64.058 | 4.4 | 1.6765 / 37.5 | element 5, patent surface 6 |
| 8 | 44.106 | 4.1 | air | patent surface 5 |
| 9 | 92.646 | 6.9 | 1.497 / 81.6 | element 6, patent surface 4 |
| 10 | -146.175 | 0.2 | air | patent surface 3 |
| 11 | 40.922 | 13 | 1.48749 / 70.2 | element 7, patent surface 2 |
| 12 | -116.54 | 42.29 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.98 | mm | 0.2 | printed | line after the table: f = 49.98 |
| bf | paraxial focus from the last surface of the table |  | 42.29 | mm | 0.169 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height. They are traced towards the
  specimen, as here.
- Aperture: it is 2 × focal length × numerical aperture, with the numerical aperture of 0.045 at the
  plots of the patent.
