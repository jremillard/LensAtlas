# Microscope objective, 15 elements, 5 mm, NA 1.1

- lens: US7889432B2/example-3
- source: US7889432B2
- example: Example 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- numerical_aperture: 1.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 15 elements with spherical surfaces only. The focal length is 5 mm, the numerical aperture on
the side of the specimen 1.1. The printed magnification is 40. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3802 | 5.68041 | 1.67003 / 47.24 | element 1, patent surface 22 |
| 2 | -19.7088 | 4.80118 | 1.603001 / 65.44 | element 2, patent surface 21 |
| 3 | 6.67493 | 3.77414 | air | patent surface 20 |
| 4 | -4.91292 | 4.36481 | 1.787971 / 47.38 | element 3, patent surface 19 |
| 5 | -23.28817 | 5.20242 | 1.49782 / 82.52 | element 4, patent surface 18 |
| 6 | -7.59369 | 0.6 | air | patent surface 17 |
| 7 | -80.82453 | 0.8001 | 1.816 / 46.62 | element 5, patent surface 16 |
| 8 | 29.95761 | 6.19995 | 1.433852 / 95.25 | element 6, patent surface 15 |
| 9 | -6.77475 | 0.99998 | 1.734 / 51.48 | element 7, patent surface 14 |
| 10 | -15.84663 | 0.6 | air | patent surface 13 |
| 11 | 14.32769 | 6.91976 | 1.433852 / 95.25 | element 8, patent surface 12 |
| 12 | -13.06968 | 1.00029 | 1.816 / 46.62 | element 9, patent surface 11 |
| 13 | 93.15791 | 5.30051 | 1.433852 / 95.25 | element 10, patent surface 10 |
| 14 | -14.26146 | 0.1 | air | patent surface 9 |
| 15 | 13.76313 | 6.37195 | 1.49782 / 82.52 | element 11, patent surface 8 |
| 16 | -14.34543 | 0.8001 | 1.7335 / 51.48 | element 12, patent surface 7 |
| 17 | 2069.54142 | 0.1 | air | patent surface 6 |
| 18 | 10.25523 | 2.95022 | 1.603001 / 65.44 | element 13, patent surface 5 |
| 19 | 41.7768 | 0.1 | air | patent surface 4 |
| 20 | 4.82991 | 4.5 | 1.83481 / 42.71 | element 14, patent surface 3 |
| 21 | 2.22844 | 1 | 1.458504 / 67.84 | element 15, patent surface 2 |
| 22 | infinity | 0.8 | 1.33255 / 55.89 | patent surface 1, water |
| 23 | infinity | 0.17 | 1.52439 / 54.3 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of this example have no label for the image height. Those of the first two
  examples are labelled up to 11, at the same magnification of 40.
