# Microscope objective, 10 elements, 10 mm, NA 0.46

- lens: US9030750B2/example-7
- source: US9030750B2
- example: Example 7
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.46
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens". It has 10 elements and
1 aspheric surface. The focal length is 10 mm, the numerical aperture on the side of the specimen
0.46. The printed magnification is 20. One surface between two thin resin layers is diffractive.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  with a nearly flat aspheric side (Sweatt model). So a package needs no grating for it. The Abbe
  number -3.453 of the layer follows from the indices for this method (10001.0 at the d line, 8274.7
  at the F line, 11170.4 at the C line).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.2.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.756 | 2.54 | 1.749 / 35.3 | element 1, patent surface 18 |
| 2 | -38.618 | 3.69 | 1.581 / 40.7 | element 2, patent surface 17 |
| 3 | 6.259 | 2.7 | air | patent surface 16 |
| 4 | -6.007 | 7 | 1.702 / 41.2 | element 3, patent surface 15 |
| 5 | 91.996 | 4.01 | 1.603 / 65.4 | element 4, patent surface 14 |
| 6 | -10.555 | 0.2 | air | patent surface 13 |
| 7 | 30.007 | 4.5 | 1.498 / 82.5 | element 5, patent surface 12 |
| 8 | -10.51 | 1.41 | 1.804 / 39.6 | element 6, patent surface 11 |
| 9 | -46.511 | 0.21 | air | patent surface 10 |
| 10 | 25.335 | 3.5 | 1.617 / 54 | element 7, patent surface 9 |
| 11 | infinity | 0.2 | 1.528 / 34.7 | patent surface 8 |
| 12 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 7 |
| 13 | infinity | 0.2 | 1.557 / 50.2 | patent surface 6 |
| 14 | infinity | 3 | 1.617 / 54 | element 8, patent surface 5 |
| 15 | -25.437 | 0.4 | air | patent surface 4 |
| 16 | 11.344 | 2.99 | 1.62 / 60.3 | element 9, patent surface 3 |
| 17 | -1902.674 | 7.49 | 1.786 / 44.2 | element 10, patent surface 2 |
| 18 | 15.373 | 4.68 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 12 | 0 | 4.61565E-08 | 2.28998E-12 | -8.36695E-13 | 1.0407E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.68 | mm | 0.0187 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 20.
