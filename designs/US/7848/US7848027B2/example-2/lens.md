# Microscope objective, 9 elements, 10 mm, NA 0.4

- lens: US7848027B2/example-2
- source: US7848027B2
- example: Example 2
- type: microscope objective
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens". It has 9 elements and
1 aspheric surface. The focal length is 10 mm, the numerical aperture on the side of the specimen
0.4. The printed magnification is 20. One surface between two thin resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.065 | 1 | 1.717 / 47.9 | element 1, patent surface 20 |
| 2 | 9.928 | 3.02 | 1.785 / 25.7 | element 2, patent surface 19 |
| 3 | 369.424 | 8.7 | air | patent surface 18 |
| 4 | infinity | 2 | 1.517 / 64.1 | patent surface 17 |
| 5 | infinity | 0.2 | 1.528 / 34.7 | patent surface 16 |
| 6 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 15 |
| 7 | infinity | 0.2 | 1.557 / 50.2 | patent surface 14 |
| 8 | infinity | 2 | 1.517 / 64.1 | patent surface 13 |
| 9 | infinity | 3 | air | patent surface 12 |
| 10 | -1988.395 | 1.21 | 1.717 / 29.5 | element 3, patent surface 11 |
| 11 | 48.109 | 5.5 | 1.498 / 82.5 | element 4, patent surface 10 |
| 12 | -18.485 | 1 | air | patent surface 9 |
| 13 | 52.955 | 5.5 | 1.498 / 82.5 | element 5, patent surface 8 |
| 14 | -17.807 | 1.19 | 1.757 / 31.6 | element 6, patent surface 7 |
| 15 | -75.78 | 0.2 | air | patent surface 6 |
| 16 | 32.74 | 3.31 | 1.603 / 65.4 | element 7, patent surface 5 |
| 17 | 164.215 | 0.21 | air | patent surface 4 |
| 18 | 16.983 | 4.8 | 1.835 / 42.7 | element 8, patent surface 3 |
| 19 | infinity | 1.94 | 1.72 / 34.7 | element 9, patent surface 2 |
| 20 | 26.11 | 16.2 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.87597E-08 | -2.81455E-14 | 7.25117E-16 | 1.14725E-18 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.2 | mm | 0.0648 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 20.
