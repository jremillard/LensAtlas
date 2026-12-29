# Microscope objective, 13 elements, 2 mm, NA 1.3

- lens: US9030750B2/example-3
- source: US9030750B2
- example: Example 3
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
| 1 | 9 | 3.99 | 1.786 / 44.2 | element 1, patent surface 27 |
| 2 | 288.713 | 0.98 | air | patent surface 26 |
| 3 | -151.126 | 4.98 | 1.72 / 50.2 | element 2, patent surface 25 |
| 4 | 2.325 | 2.84 | air | patent surface 24 |
| 5 | -3.106 | 7.35 | 1.72 / 50.2 | element 3, patent surface 23 |
| 6 | 85.258 | 4.66 | 1.62 / 60.3 | element 4, patent surface 22 |
| 7 | -7.652 | 3.49 | air | patent surface 21 |
| 8 | -253.129 | 1.5 | 1.618 / 49.8 | element 5, patent surface 20 |
| 9 | 18.094 | 6.04 | 1.498 / 82.5 | element 6, patent surface 19 |
| 10 | -8.573 | 0.97 | 1.697 / 55.5 | element 7, patent surface 18 |
| 11 | -20.465 | 0.99 | air | patent surface 17 |
| 12 | 13.587 | 6.72 | 1.498 / 82.5 | element 8, patent surface 16 |
| 13 | -12.046 | 1.03 | 1.606 / 43.7 | element 9, patent surface 15 |
| 14 | 11.489 | 3.63 | 1.498 / 82.5 | element 10, patent surface 14 |
| 15 | -194.205 | 0.2 | air | patent surface 13 |
| 16 | infinity | 1.5 | 1.518 / 59 | patent surface 12 |
| 17 | infinity | 0.2 | 1.528 / 34.7 | patent surface 11 |
| 18 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 10 |
| 19 | infinity | 0.2 | 1.557 / 50.2 | patent surface 9 |
| 20 | infinity | 1.5 | 1.518 / 59 | patent surface 8 |
| 21 | infinity | 0.16 | air | patent surface 7 |
| 22 | 11.836 | 2.63 | 1.603 / 65.4 | element 11, patent surface 6 |
| 23 | 41.641 | 0.24 | air | patent surface 5 |
| 24 | 5.654 | 3.48 | 1.603 / 65.4 | element 12, patent surface 4 |
| 25 | 9.109 | 0.22 | air | patent surface 3 |
| 26 | 2.663 | 3.39 | 1.518 / 59 | element 13, patent surface 2 |
| 27 | infinity | 0.22 | 1.515 / 41.4 | patent surface 1, immersion oil |
| 28 | infinity | 0.17 | 1.522 | cover glass, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 18 | 0 | 6.81197E-08 | -3.08352E-10 | 6.70196E-14 | 6.32486E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.17 after the last surface: the paraxial focus is at 0.17754. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 100.
