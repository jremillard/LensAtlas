# Microscope objective, 11 elements, 4 mm, NA 0.55

- lens: US7848027B2/example-1
- source: US7848027B2
- example: Example 1
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- numerical_aperture: 0.55
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens". It has 11 elements and
1 aspheric surface. The focal length is 4 mm, the numerical aperture on the side of the specimen
0.55. The printed magnification is 50. One surface between two thin resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.4.
- Field: image heights up to 0.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.382 | 0.99 | 1.64 / 60.1 | element 1, patent surface 23 |
| 2 | 5.937 | 1.49 | 1.847 / 23.8 | element 2, patent surface 22 |
| 3 | 24.965 | 13 | air | patent surface 21 |
| 4 | infinity | 2 | 1.517 / 64.1 | patent surface 20 |
| 5 | infinity | 0.2 | 1.528 / 34.7 | patent surface 19 |
| 6 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 18 |
| 7 | infinity | 0.2 | 1.557 / 50.2 | patent surface 17 |
| 8 | infinity | 2 | 1.517 / 64.1 | patent surface 16 |
| 9 | infinity | 2.96 | air | patent surface 15 |
| 10 | -71.692 | 0.96 | 1.723 / 38 | element 3, patent surface 14 |
| 11 | 20.925 | 3.94 | 1.498 / 82.5 | element 4, patent surface 13 |
| 12 | -23.853 | 0.08 | air | patent surface 12 |
| 13 | 45.604 | 4.49 | 1.498 / 82.5 | element 5, patent surface 11 |
| 14 | -13.795 | 1.28 | 1.613 / 44.3 | element 6, patent surface 10 |
| 15 | 18.87 | 4.53 | 1.498 / 82.5 | element 7, patent surface 9 |
| 16 | -41.299 | 0.16 | air | patent surface 8 |
| 17 | 25.541 | 4 | 1.498 / 82.5 | element 8, patent surface 7 |
| 18 | -109.123 | 0.11 | air | patent surface 6 |
| 19 | 24.548 | 1.11 | 1.795 / 28.7 | element 9, patent surface 5 |
| 20 | 16.02 | 4.19 | 1.498 / 82.5 | element 10, patent surface 4 |
| 21 | -126.51 | 0.09 | air | patent surface 3 |
| 22 | 11.572 | 2.78 | 1.903 / 35.7 | element 11, patent surface 2 |
| 23 | 18.98 | 12.1 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.84615E-08 | 6.10986E-12 | -4.20109E-14 | 4.07645E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12.1 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 50: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 50.
