# Microscope objective, 15 elements, 5 mm, NA 1.1

- lens: US7889432B2/table-6
- source: US7889432B2
- example: Table 6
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
| 1 | 8.85307 | 3.6 | 1.762001 / 40.1 | element 1, patent surface 23 |
| 2 | 71.05278 | 1.4 | 1.618 / 63.33 | element 2, patent surface 22 |
| 3 | 6.2002 | 4.79725 | air | patent surface 21 |
| 4 | -6.41029 | 7.30023 | 1.56384 / 60.67 | element 3, patent surface 20 |
| 5 | 16.56623 | 5.00015 | 1.49782 / 82.52 | element 4, patent surface 19 |
| 6 | -9.25434 | 0.14777 | air | patent surface 18 |
| 7 | -14.31749 | 0.9001 | 1.816 / 46.62 | element 5, patent surface 17 |
| 8 | 29.13064 | 6.00511 | 1.433852 / 95.25 | element 6, patent surface 16 |
| 9 | -14.56569 | 1.00238 | air | patent surface 15 |
| 10 | 21.70892 | 5.99963 | 1.433852 / 95.25 | element 7, patent surface 14 |
| 11 | -12.5892 | 0.99996 | 1.816 / 46.62 | element 8, patent surface 13 |
| 12 | -40.50031 | 0.1493 | air | patent surface 12 |
| 13 | 22.00861 | 7.2994 | 1.43425 / 95 | element 9, patent surface 11 |
| 14 | -17.3481 | 0.99973 | 1.754999 / 52.32 | element 10, patent surface 10 |
| 15 | -33.27978 | 0.14729 | air | patent surface 9 |
| 16 | 16.53076 | 7.99889 | 1.49782 / 82.52 | element 11, patent surface 8 |
| 17 | -12.75164 | 0.79925 | 1.517417 / 52.43 | element 12, patent surface 7 |
| 18 | -225.81901 | 0.14436 | air | patent surface 6 |
| 19 | 6.49147 | 3.2991 | 1.5924 / 68.3 | element 13, patent surface 5 |
| 20 | 9.03009 | 0.16853 | air | patent surface 4 |
| 21 | 4.37124 | 3.6 | 1.83481 / 42.71 | element 14, patent surface 3 |
| 22 | 1.55 | 0.8 | 1.458504 / 67.84 | element 15, patent surface 2 |
| 23 | infinity | 0.6 | 1.33255 / 55.89 | patent surface 1, water |
| 24 | infinity | 0.17 | 1.52439 / 54.3 | cover glass, to the specimen |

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
