# Microscope objective, 15 elements, 5 mm, NA 1.1

- lens: US7889432B2/example-4
- source: US7889432B2
- example: Example 4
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
| 1 | 9.66837 | 5.3162 | 1.623741 / 47.04 | element 1, patent surface 22 |
| 2 | -16.39243 | 4.07026 | 1.603001 / 65.44 | element 2, patent surface 21 |
| 3 | 6.01874 | 3.70962 | air | patent surface 20 |
| 4 | -4.80935 | 4.02871 | 1.729157 / 54.68 | element 3, patent surface 19 |
| 5 | 25.45622 | 4.48166 | 1.49782 / 82.52 | element 4, patent surface 18 |
| 6 | -6.87276 | 0.10009 | air | patent surface 17 |
| 7 | -108.89642 | 0.82118 | 1.816 / 46.62 | element 5, patent surface 16 |
| 8 | 52.38293 | 5.63124 | 1.433852 / 95.25 | element 6, patent surface 15 |
| 9 | -7.04219 | 1.24092 | 1.816 / 46.62 | element 7, patent surface 14 |
| 10 | -14.35077 | 0.10004 | air | patent surface 13 |
| 11 | 17.45342 | 7.21342 | 1.433852 / 95.25 | element 8, patent surface 12 |
| 12 | -11.843 | 1.32984 | 1.6968 / 55.53 | element 9, patent surface 11 |
| 13 | 61.40744 | 6.38679 | 1.49782 / 82.52 | element 10, patent surface 10 |
| 14 | -14.49814 | 0.1 | air | patent surface 9 |
| 15 | 10.48606 | 6.14763 | 1.433852 / 95.25 | element 11, patent surface 8 |
| 16 | -18.08764 | 0.80887 | 1.83481 / 42.71 | element 12, patent surface 7 |
| 17 | 46.75812 | 0.10069 | air | patent surface 6 |
| 18 | 11.98507 | 2.9328 | 1.64 / 60.08 | element 13, patent surface 5 |
| 19 | 226.2951 | 0.1 | air | patent surface 4 |
| 20 | 4.97287 | 4.5 | 1.83481 / 42.71 | element 14, patent surface 3 |
| 21 | 2.89879 | 1 | 1.458504 / 67.84 | element 15, patent surface 2 |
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
