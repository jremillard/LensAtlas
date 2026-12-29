# Microscope objective, 10 elements, 10 mm, NA 0.75

- lens: US5729391A/embodiment-2
- source: US5729391A
- example: Embodiment 2
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.75
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens". It has 10
elements with spherical surfaces only. The focal length is 10 mm, the numerical aperture on the side
of the specimen 0.75. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.3198 | 2.1 | 1.52682 / 51.35 | element 1, patent surface 16 |
| 2 | 30.036 | 5.15 | 1.72342 / 37.9 | element 2, patent surface 15 |
| 3 | -25.703 | 16.1 | air | patent surface 14 |
| 4 | -79.429 | 1.4 | 1.52682 / 51.35 | element 3, patent surface 13 |
| 5 | 31.88 | 7 | 1.43388 / 95.56 | element 4, patent surface 12 |
| 6 | -15.2012 | 1.7 | 1.67162 / 38.79 | element 5, patent surface 11 |
| 7 | -26.409 | 0.15 | air | patent surface 10 |
| 8 | 19.6043 | 7 | 1.43388 / 95.56 | element 6, patent surface 9 |
| 9 | -21.8002 | 1.2 | 1.67162 / 38.79 | element 7, patent surface 8 |
| 10 | 60.92 | 0.15 | air | patent surface 7 |
| 11 | 25.666 | 3.5 | 1.49782 / 82.51 | element 8, patent surface 6 |
| 12 | -129.288 | 0.3 | air | patent surface 5 |
| 13 | 13.13 | 5.4 | 1.49782 / 82.51 | element 9, patent surface 4 |
| 14 | 36.911 | 0.15 | air | patent surface 3 |
| 15 | 8.7301 | 8.95 | 1.6935 / 53.74 | element 10, patent surface 2 |
| 16 | 4.7705 | 1.24 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table or the text next to it |

## Printed but not compared

- Distance of 1.24 after the last surface: the paraxial focus is at 1.361. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.75 gives an RMS wavefront error of 0.059
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  20, and the light is traced backwards here.
