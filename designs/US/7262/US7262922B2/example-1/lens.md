# Microscope objective, 16 elements, 3.339 mm, NA 1.2

- lens: US7262922B2/example-1
- source: US7262922B2
- example: Example 1
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.339
- numerical_aperture: 1.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 16 elements with spherical surfaces only. The focal length is 3.339 mm, the numerical
aperture on the side of the specimen 1.2. The printed magnification is 60. It is an immersion
objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.0136.
- Field: image heights up to 0.2083.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3147 | 3.4 | 1.65412 / 39.7 | element 1, patent surface 24 |
| 2 | infinity | 5.406 | 1.6968 / 55.5 | element 2, patent surface 23 |
| 3 | 4.3737 | 3.06 | air | patent surface 22 |
| 4 | -3.5807 | 6.482 | 1.56384 / 60.7 | element 3, patent surface 21 |
| 5 | 60 | 4.378 | 1.49782 / 82.5 | element 4, patent surface 20 |
| 6 | -7.7784 | 0.2 | air | patent surface 19 |
| 7 | -26.7738 | 1 | 1.6134 / 44.3 | element 5, patent surface 18 |
| 8 | 12.3963 | 6.81 | 1.43385 / 95.3 | element 6, patent surface 17 |
| 9 | -8.935 | 1.5 | 1.755 / 52.3 | element 7, patent surface 16 |
| 10 | -12.7744 | 0.2 | air | patent surface 15 |
| 11 | 16.2293 | 6.801 | 1.43385 / 95.3 | element 8, patent surface 14 |
| 12 | -13.1388 | 1 | 1.64 / 60.1 | element 9, patent surface 13 |
| 13 | 81.653 | 1 | air | patent surface 12 |
| 14 | 16.3408 | 6.69 | 1.43385 / 95.3 | element 10, patent surface 11 |
| 15 | -12.9423 | 1 | 1.56384 / 60.7 | element 11, patent surface 10 |
| 16 | -63.7879 | 0.15 | air | patent surface 9 |
| 17 | 11.4194 | 7.085 | 1.49782 / 82.5 | element 12, patent surface 8 |
| 18 | -11.5315 | 1 | 1.51742 / 52.3 | element 13, patent surface 7 |
| 19 | 29.0367 | 0.15 | air | patent surface 6 |
| 20 | 6.3002 | 2.65 | 1.5924 / 68.3 | element 14, patent surface 5 |
| 21 | 14.8612 | 0.1 | air | patent surface 4 |
| 22 | 3.0349 | 2.8 | 1.816 / 46.6 | element 15, patent surface 3 |
| 23 | 1.1 | 0.7 | 1.4585 / 67.8 | element 16, patent surface 2 |
| 24 | 29.3564 | 0.27 | 1.33249 / 55.97 | patent surface 1, water |
| 25 | infinity | 0.17 | 1.52216 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.339 | mm | 0.0134 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 25 and a magnification of 60.
