# Microscope objective, 8 elements, 10 mm, NA 0.5

- lens: US5798870A/embodiment-1
- source: US5798870A
- example: Embodiment 1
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
| 1 | -11.5001 | 2.1 | 1.5014 / 56.4 | element 1, patent surface 13 |
| 2 | 12.5 | 3.45 | 1.6034 / 38 | element 2, patent surface 12 |
| 3 | -27.893 | 14.35 | air | patent surface 11 |
| 4 | 213.923 | 5.95 | 1.4339 / 95.6 | element 3, patent surface 10 |
| 5 | -11.5001 | 1.3 | 1.6889 / 31.1 | element 4, patent surface 9 |
| 6 | -28.89 | 0.9 | air | patent surface 8 |
| 7 | 41.984 | 1.5 | 1.6034 / 38 | element 5, patent surface 7 |
| 8 | 16.7003 | 5.7 | 1.4339 / 95.6 | element 6, patent surface 6 |
| 9 | -30.946 | 0.85 | air | patent surface 5 |
| 10 | 13.8449 | 6.05 | 1.4978 / 82.5 | element 7, patent surface 4 |
| 11 | 299.947 | 0.25 | air | patent surface 3 |
| 12 | 9.3534 | 9.8 | 1.5638 / 60.7 | element 8, patent surface 2 |
| 13 | 4.8011 | 1.8 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 1.8 after the last surface: the paraxial focus is at 2.315. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  20, and the light is traced backwards here.
