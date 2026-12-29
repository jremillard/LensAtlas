# Microscope objective, 16 elements, 5 mm, NA 1.15

- lens: US7889432B2/example-2
- source: US7889432B2
- example: Example 2
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- numerical_aperture: 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 16 elements with spherical surfaces only. The focal length is 5 mm, the numerical aperture on
the side of the specimen 1.15. The printed magnification is 40. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.5.
- Field: image heights up to 0.275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1886 | 3.5 | 1.8044 / 39.59 | element 1, patent surface 24 |
| 2 | -36.3621 | 2.4 | 1.6516 / 58.54 | element 2, patent surface 23 |
| 3 | 6.0286 | 3.7 | air | patent surface 22 |
| 4 | -5.7001 | 4.9 | 1.6968 / 55.52 | element 3, patent surface 21 |
| 5 | 100.8951 | 5 | 1.49782 / 82.52 | element 4, patent surface 20 |
| 6 | -8.8639 | 0.15 | air | patent surface 19 |
| 7 | -27.7207 | 1 | 1.816 / 46.62 | element 5, patent surface 18 |
| 8 | 36.1556 | 5.3 | 1.43425 / 95.02 | element 6, patent surface 17 |
| 9 | -12.105 | 1.2 | 1.56384 / 60.69 | element 7, patent surface 16 |
| 10 | -15.2914 | 0.6 | air | patent surface 15 |
| 11 | 19.379 | 7.7 | 1.43385 / 95.25 | element 8, patent surface 14 |
| 12 | -14.2255 | 1 | 1.816 / 46.62 | element 9, patent surface 13 |
| 13 | -117.3791 | 0.15 | air | patent surface 12 |
| 14 | 20.324 | 7.6 | 1.43425 / 95.02 | element 10, patent surface 11 |
| 15 | -16.8679 | 1 | 1.7432 / 49.34 | element 11, patent surface 10 |
| 16 | -38.1788 | 0.2 | air | patent surface 9 |
| 17 | 16.8775 | 8.4 | 1.49782 / 82.52 | element 12, patent surface 8 |
| 18 | -13.6111 | 1 | 1.51742 / 52.43 | element 13, patent surface 7 |
| 19 | -197.105 | 0.15 | air | patent surface 6 |
| 20 | 7.9348 | 3.1 | 1.49782 / 82.52 | element 14, patent surface 5 |
| 21 | 14.2897 | 0.15 | air | patent surface 4 |
| 22 | 4.5203 | 4.2 | 1.83481 / 42.71 | element 15, patent surface 3 |
| 23 | 1.801 | 0.85 | 1.4585 / 67.85 | element 16, patent surface 2 |
| 24 | infinity | 0.63 | 1.33255 / 55.89 | patent surface 1, water |
| 25 | infinity | 0.17 | 1.52439 / 54.3 | cover glass, to the specimen |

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
