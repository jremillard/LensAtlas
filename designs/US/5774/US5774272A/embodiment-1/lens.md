# Microscope objective, 9 elements, 100 mm, NA 0.1

- lens: US5774272A/embodiment-1
- source: US5774272A
- example: Embodiment 1
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Low-magnification apochromatic
microscope objective lens". It has 9 elements with spherical surfaces only. The focal length is 100
mm, the numerical aperture on the side of the specimen 0.1. The printed magnification is 2.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 20.
- Field: image heights up to 6.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.164 | 4.8 | 1.49782 / 82.52 | element 1, patent surface 14 |
| 2 | -68.121 | 1.3 | 1.6968 / 55.6 | element 2, patent surface 13 |
| 3 | 248.185 | 0.1 | air | patent surface 12 |
| 4 | 22.894 | 3.2 | 1.49782 / 82.52 | element 3, patent surface 11 |
| 5 | 45.031 | 0.1 | air | patent surface 10 |
| 6 | 15.356 | 4.2 | 1.49782 / 82.52 | element 4, patent surface 9 |
| 7 | 187.326 | 2.5 | 1.69911 / 27.83 | element 5, patent surface 8 |
| 8 | -46.357 | 4.3 | 1.67163 / 38.8 | element 6, patent surface 7 |
| 9 | 8.87 | 13 | air | patent surface 6 |
| 10 | -8.236 | 1.3 | 1.74443 / 49.52 | element 7, patent surface 5 |
| 11 | 21.8 | 3.5 | 1.59951 / 35.51 | element 8, patent surface 4 |
| 12 | -18.208 | 14 | air | patent surface 3 |
| 13 | 225.481 | 3.2 | 1.67025 / 57.53 | element 9, patent surface 2 |
| 14 | -21.504 | 9 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table or the text next to it |

## Printed but not compared

- Distance of 9 after the last surface: the paraxial focus is at 8.8061. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 2: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.1 gives an RMS wavefront error of 0.013
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  2, and the light is traced backwards here.
