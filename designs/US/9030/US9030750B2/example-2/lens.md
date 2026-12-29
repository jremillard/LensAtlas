# Microscope objective, 13 elements, 2 mm, NA 1.3

- lens: US9030750B2/example-2
- source: US9030750B2
- example: Example 2
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens". It has 13 elements and
1 aspheric surface. The focal length is 2 mm, the numerical aperture on the side of the specimen
1.3. The printed magnification is 100. It is an immersion objective. One surface between two thin
resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.2.
- Field: image heights up to 0.125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.232 | 3.99 | 1.786 / 44.2 | element 1, patent surface 26 |
| 2 | -60.987 | 4.98 | 1.713 / 53.9 | element 2, patent surface 25 |
| 3 | 2.308 | 2.86 | air | patent surface 24 |
| 4 | -3.041 | 7.36 | 1.729 / 54.7 | element 3, patent surface 23 |
| 5 | 61.353 | 4.68 | 1.603 / 65.4 | element 4, patent surface 22 |
| 6 | -7.487 | 3.5 | air | patent surface 21 |
| 7 | -231.449 | 1.5 | 1.624 / 47 | element 5, patent surface 20 |
| 8 | 18.386 | 6.05 | 1.498 / 82.5 | element 6, patent surface 19 |
| 9 | -8.505 | 0.98 | 1.697 / 55.5 | element 7, patent surface 18 |
| 10 | -19.71 | 1 | air | patent surface 17 |
| 11 | 13.511 | 6.72 | 1.498 / 82.5 | element 8, patent surface 16 |
| 12 | -12.55 | 1.03 | 1.613 / 44.3 | element 9, patent surface 15 |
| 13 | 11.434 | 3.62 | 1.498 / 82.5 | element 10, patent surface 14 |
| 14 | -95.573 | 0.2 | air | patent surface 13 |
| 15 | infinity | 1.5 | 1.518 / 59 | patent surface 12 |
| 16 | infinity | 0.2 | 1.528 / 34.7 | patent surface 11 |
| 17 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 10 |
| 18 | infinity | 0.2 | 1.557 / 50.2 | patent surface 9 |
| 19 | infinity | 1.5 | 1.518 / 59 | patent surface 8 |
| 20 | infinity | 0.15 | air | patent surface 7 |
| 21 | 11.264 | 2.62 | 1.498 / 82.5 | element 11, patent surface 6 |
| 22 | 45.586 | 0.22 | air | patent surface 5 |
| 23 | 5.64 | 3.46 | 1.603 / 65.4 | element 12, patent surface 4 |
| 24 | 9.283 | 0.19 | air | patent surface 3 |
| 25 | 2.63 | 3.41 | 1.518 / 59 | element 13, patent surface 2 |
| 26 | infinity | 0.22 | 1.515 / 41.4 | patent surface 1, immersion oil |
| 27 | infinity | 0.17 | 1.522 | cover glass, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 17 | 0 | 4.74734E-08 | -2.5771E-10 | 1.55521E-13 | 4.49132E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.17 after the last surface: the paraxial focus is at 0.16449. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 100.
