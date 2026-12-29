# Microscope objective, 10 elements, 3.33 mm, NA 0.85

- lens: US5861996A/table-ii
- source: US5861996A
- example: Table II
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens system for a
microscope". It has 10 elements with spherical surfaces only. The focal length is 3.33 mm, the
numerical aperture on the side of the specimen 0.85. The printed magnification is 60.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.661.
- Field: image heights up to 0.21.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.59 | 1.5 | 1.60311 / 60.64 | element 1, patent surface 16 |
| 2 | 5.76 | 3.13 | 1.60342 / 38.03 | element 2, patent surface 15 |
| 3 | -22.02 | 20 | air | patent surface 14 |
| 4 | -11.41 | 3 | 1.552 / 49.71 | element 3, patent surface 13 |
| 5 | 10.24 | 5.5 | 1.43388 / 95.57 | element 4, patent surface 12 |
| 6 | -14.03 | 0.13 | air | patent surface 11 |
| 7 | 29.48 | 6.5 | 1.43388 / 95.57 | element 5, patent surface 10 |
| 8 | -8.65 | 1.5 | 1.57501 / 41.42 | element 6, patent surface 9 |
| 9 | -40.18 | 1.88 | air | patent surface 8 |
| 10 | 13.67 | 7 | 1.44488 / 95.57 | element 7, patent surface 7 |
| 11 | -11.5 | 2 | 1.60342 / 38.03 | element 8, patent surface 6 |
| 12 | -21.25 | 0.25 | air | patent surface 5 |
| 13 | 8.7 | 3.63 | 1.47982 / 82.52 | element 9, patent surface 4 |
| 14 | 25.78 | 0.25 | air | patent surface 3 |
| 15 | 3.92 | 4.75 | 1.60311 / 60.64 | element 10, patent surface 2 |
| 16 | 2.39 | 0.85 | air | patent surface 1 |
| 17 | infinity | 0.17 | 1.522 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.17 after the last surface: the paraxial focus is at 0.12517. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two printed indices look like misprints: 1.47982 (Abbe number 82.52) for 1.49782, and 1.44488
  (95.57) for 1.43388. With those the focus would be in the printed plane. The printed values are
  used here.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 12.6, at a magnification of
  60, and the light is traced backwards here.
