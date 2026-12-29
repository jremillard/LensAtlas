# Microscope objective, 8 elements, 10 mm, NA 0.5

- lens: US5798870A/embodiment-3
- source: US5798870A
- example: Embodiment 3
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.5
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens and
microscope". It has 8 elements with spherical surfaces only. The focal length is 10 mm, the
numerical aperture on the side of the specimen 0.5. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.9087 | 1.55 | 1.5268 / 51.4 | element 1, patent surface 13 |
| 2 | 17.0491 | 3.5 | 1.6034 / 38 | element 2, patent surface 12 |
| 3 | -22.4254 | 24.55 | air | patent surface 11 |
| 4 | -166.52 | 1.2 | 1.6727 / 32.2 | element 3, patent surface 10 |
| 5 | 23.5021 | 3.8 | 1.4339 / 95.6 | element 4, patent surface 9 |
| 6 | -23.5021 | 0.2 | air | patent surface 8 |
| 7 | 23.5021 | 3.8 | 1.4339 / 95.6 | element 5, patent surface 7 |
| 8 | -23.5021 | 1.5 | 1.6034 / 38 | element 6, patent surface 6 |
| 9 | -99.141 | 0.2 | air | patent surface 5 |
| 10 | 13.817 | 4.95 | 1.4978 / 82.5 | element 7, patent surface 4 |
| 11 | 63.39 | 0.4 | air | patent surface 3 |
| 12 | 9.25 | 10 | 1.5638 / 60.7 | element 8, patent surface 2 |
| 13 | 4.9107 | 2.1 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 2.1 after the last surface: the paraxial focus is at 2.6399. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.5 gives an RMS wavefront error of 0.088
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  20, and the light is traced backwards here.
