# Stereo microscope objective, 4 elements, 99.998 mm

- lens: US4640586A/embodiment-1
- source: US4640586A
- example: Embodiment 1
- type: stereo microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.998
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd. from the patent "Objective for a
binocular stereomicroscope". It has 4 elements with spherical surfaces only. The focal length is
99.998 mm.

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
- Entrance pupil diameter 18.
- Field: image heights up to 16.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 266.591 | 4.3 | 1.8044 / 39.6 | element 1, patent surface 7 |
| 2 | -124.521 | 5.1 | air | patent surface 6 |
| 3 | -40.843 | 3.7 | 1.6765 / 37.5 | element 2, patent surface 5 |
| 4 | 69.029 | 11 | 1.50137 / 56.4 | element 3, patent surface 4 |
| 5 | -64.898 | 0.2 | air | patent surface 3 |
| 6 | 1403.259 | 8 | 1.48749 / 70.2 | element 4, patent surface 2 |
| 7 | -48.005 | 102.14 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.998 | mm | 0.4 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 102.14 | mm | 0.409 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height. They are traced towards the
  specimen, as here.
- Aperture: it is 2 × focal length × numerical aperture, with the numerical aperture of 0.09 at the
  plots of the patent.
