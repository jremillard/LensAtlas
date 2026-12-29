# Microscope objective, 13 elements, 2 mm, NA 0.8

- lens: US7848027B2/example-3
- source: US7848027B2
- example: Example 3
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens". It has 13 elements and
1 aspheric surface. The focal length is 2 mm, the numerical aperture on the side of the specimen
0.8. The printed magnification is 100. One surface between two thin resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.2.
- Field: image heights up to 0.125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.851 | 0.96 | 1.624 / 47.1 | element 1, patent surface 26 |
| 2 | 3.748 | 2.47 | 1.755 / 27.5 | element 2, patent surface 25 |
| 3 | -4.497 | 0.98 | 1.744 / 44.8 | element 3, patent surface 24 |
| 4 | 12.648 | 10.95 | air | patent surface 23 |
| 5 | infinity | 2 | 1.517 / 64.1 | patent surface 22 |
| 6 | infinity | 0.2 | 1.528 / 34.7 | patent surface 21 |
| 7 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 20 |
| 8 | infinity | 0.2 | 1.557 / 50.2 | patent surface 19 |
| 9 | infinity | 2 | 1.517 / 64.1 | patent surface 18 |
| 10 | infinity | 1.83 | air | patent surface 17 |
| 11 | -35.41 | 0.97 | 1.804 / 46.6 | element 4, patent surface 16 |
| 12 | 16.869 | 4.63 | 1.498 / 82.5 | element 5, patent surface 15 |
| 13 | -17.067 | 0.18 | air | patent surface 14 |
| 14 | 18.406 | 5.5 | 1.498 / 82.5 | element 6, patent surface 13 |
| 15 | -16.853 | 1.48 | 1.654 / 39.7 | element 7, patent surface 12 |
| 16 | 17.07 | 5.47 | 1.498 / 82.5 | element 8, patent surface 11 |
| 17 | -24.291 | 0.2 | air | patent surface 10 |
| 18 | 21.356 | 6.71 | 1.498 / 82.5 | element 9, patent surface 9 |
| 19 | -16.671 | 1.3 | 1.624 / 47.1 | element 10, patent surface 8 |
| 20 | 78.96 | 0.21 | air | patent surface 7 |
| 21 | 19.912 | 3.21 | 1.498 / 82.5 | element 11, patent surface 6 |
| 22 | 129.471 | 0.16 | air | patent surface 5 |
| 23 | 11.278 | 2.9 | 1.603 / 65.4 | element 12, patent surface 4 |
| 24 | 20.141 | 0.11 | air | patent surface 3 |
| 25 | 6.831 | 2.78 | 1.835 / 42.7 | element 13, patent surface 2 |
| 26 | 9.091 | 5.62 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 7 | 0 | 3.87597E-08 | 6.36546E-13 | -3.74049E-15 | -7.79187E-18 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.62 | mm | 0.0225 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 100.
