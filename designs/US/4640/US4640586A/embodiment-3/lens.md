# Stereo microscope objective, 6 elements, 133.1 mm

- lens: US4640586A/embodiment-3
- source: US4640586A
- example: Embodiment 3
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 133.1
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd. from the patent "Objective for a
binocular stereomicroscope". It has 6 elements with spherical surfaces only. The focal length is
133.1 mm.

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
- Entrance pupil diameter 18.6.
- Field: image heights up to 21.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.572 | 6.7 | 1.48749 / 70.2 | element 1, patent surface 10 |
| 2 | infinity | 5.2 | air | patent surface 9 |
| 3 | -47.354 | 4 | 1.6445 / 40.8 | element 2, patent surface 8 |
| 4 | infinity | 8.2 | 1.70154 / 41.2 | element 3, patent surface 7 |
| 5 | -52.761 | 0.3 | air | patent surface 6 |
| 6 | 296.631 | 5 | 1.48749 / 70.2 | element 4, patent surface 5 |
| 7 | -137.71 | 4 | 1.6445 / 40.8 | element 5, patent surface 4 |
| 8 | 54.935 | 1.9 | air | patent surface 3 |
| 9 | 86.686 | 6.5 | 1.641 / 56.9 | element 6, patent surface 2 |
| 10 | -211.535 | 117.34 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.1 | mm | 0.532 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 117.34 | mm | 0.469 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height. They are traced towards the
  specimen, as here.
- Aperture: it is 2 × focal length × numerical aperture, with the numerical aperture of 0.07 at the
  plots of the patent.
