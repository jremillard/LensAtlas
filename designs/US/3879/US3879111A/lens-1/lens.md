# Microscope objective, 8 elements, 5.066 mm, NA 0.65

- lens: US3879111A/lens-1
- source: US3879111A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.066
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has 8
elements with spherical surfaces only. The focal length is 5.066 mm, the numerical aperture on the
side of the specimen 0.65. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.5858.
- Field: image heights up to 0.375.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.803 | 0.78 | 1.62012 / 49.6 | element 1, patent surface 13 |
| 2 | 27.195 | 2.29 | 1.72 / 50.3 | element 2, patent surface 12 |
| 3 | -8.3 | 14.54 | air | patent surface 11 |
| 4 | 11.865 | 4.57 | 1.48656 / 84.5 | element 3, patent surface 10 |
| 5 | -8.806 | 0.88 | 1.8044 / 39.6 | element 4, patent surface 9 |
| 6 | 121.77 | 0.56 | air | patent surface 8 |
| 7 | 8.871 | 4.33 | 1.48656 / 84.5 | element 5, patent surface 7 |
| 8 | -9.205 | 0.88 | 1.57501 / 41.5 | element 6, patent surface 6 |
| 9 | -56.4 | 0.28 | air | patent surface 5 |
| 10 | 6.864 | 1.68 | 1.48656 / 84.5 | element 7, patent surface 4 |
| 11 | 28.341 | 0.25 | air | patent surface 3 |
| 12 | 3.77 | 3.92 | 1.7737 / 49.4 | element 8, patent surface 2 |
| 13 | 2.166 | 0.717 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.066 | mm | 0.0203 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.717 after the last surface: the paraxial focus is at 0.58944. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.65 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled with a field number of 30, at a magnification of 40.
