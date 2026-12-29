# Microscope objective, 7 elements, 100 mm, NA 0.1

- lens: US5774272A/embodiment-3
- source: US5774272A
- example: Embodiment 3
- type: microscope objective
- elements: 7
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
microscope objective lens". It has 7 elements with spherical surfaces only. The focal length is 100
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
| 1 | 26.602 | 5 | 1.43385 / 95.25 | element 1, patent surface 12 |
| 2 | -41.591 | 1.3 | 1.713 / 53.93 | element 2, patent surface 11 |
| 3 | 308.98 | 0.1 | air | patent surface 10 |
| 4 | 20.254 | 3.5 | 1.49782 / 82.52 | element 3, patent surface 9 |
| 5 | 112.38 | 5.5 | air | patent surface 8 |
| 6 | 16.113 | 4.5 | 1.49782 / 82.52 | element 4, patent surface 7 |
| 7 | infinity | 5.5 | 1.552 / 49.71 | element 5, patent surface 6 |
| 8 | 8.158 | 8.5 | air | patent surface 5 |
| 9 | -7.229 | 2.5 | 1.64006 / 60.04 | element 6, patent surface 4 |
| 10 | -71.787 | 14.8 | air | patent surface 3 |
| 11 | 47.216 | 3.2 | 1.72342 / 37.9 | element 7, patent surface 2 |
| 12 | -29.548 | 8.88 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.88 | mm | 0.05 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 2: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.1 gives an RMS wavefront error of 0.014
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  2, and the light is traced backwards here.
