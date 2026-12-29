# Microscope objective, 17 elements, 5 mm, NA 1.1

- lens: US7889432B2/example-1
- source: US7889432B2
- example: Example 1
- type: microscope objective
- elements: 17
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
It has 17 elements with spherical surfaces only. The focal length is 5 mm, the numerical aperture on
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
- Field: image heights up to 0.275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.5764 | 3.7 | 1.65412 / 39.68 | element 1, patent surface 25 |
| 2 | -62.41 | 4.2 | 1.603 / 65.44 | element 2, patent surface 24 |
| 3 | 6.7892 | 3.7 | air | patent surface 23 |
| 4 | -5.8298 | 3.7 | 1.72916 / 54.68 | element 3, patent surface 22 |
| 5 | -136.4169 | 4.8 | 1.49782 / 82.52 | element 4, patent surface 21 |
| 6 | -8.2812 | 0.2 | air | patent surface 20 |
| 7 | -33.6538 | 1 | 1.6516 / 58.54 | element 5, patent surface 19 |
| 8 | 30.013 | 4.9 | 1.43385 / 95.25 | element 6, patent surface 18 |
| 9 | -12.1848 | 1.2 | 1.72916 / 54.68 | element 7, patent surface 17 |
| 10 | -18.597 | 0.6 | air | patent surface 16 |
| 11 | 22.1706 | 5.3 | 1.43425 / 95.02 | element 8, patent surface 15 |
| 12 | -13.6514 | 1 | 1.816 / 46.62 | element 9, patent surface 14 |
| 13 | 60.1991 | 3 | 1.49782 / 82.52 | element 10, patent surface 13 |
| 14 | -33.0211 | 0.15 | air | patent surface 12 |
| 15 | 20.8331 | 7.8 | 1.43425 / 95.02 | element 11, patent surface 11 |
| 16 | -13.7427 | 1 | 1.72916 / 54.68 | element 12, patent surface 10 |
| 17 | -31.7086 | 0.15 | air | patent surface 9 |
| 18 | 15.2912 | 7.7 | 1.49782 / 82.52 | element 13, patent surface 8 |
| 19 | -13.4779 | 1 | 1.51742 / 52.43 | element 14, patent surface 7 |
| 20 | -130.1706 | 0.15 | air | patent surface 6 |
| 21 | 7.9243 | 3.1 | 1.49782 / 82.52 | element 15, patent surface 5 |
| 22 | 13.2217 | 0.1 | air | patent surface 4 |
| 23 | 4.5075 | 4.1 | 1.816 / 46.62 | element 16, patent surface 3 |
| 24 | 1.8603 | 0.8 | 1.4585 / 67.85 | element 17, patent surface 2 |
| 25 | infinity | 0.8 | 1.33255 / 55.89 | patent surface 1, water |
| 26 | infinity | 0.17 | 1.52439 / 54.3 | cover glass, to the specimen |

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
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 40,
  and the light is traced backwards here.
