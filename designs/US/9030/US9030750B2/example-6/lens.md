# Microscope objective, 9 elements, 10 mm, NA 0.46

- lens: US9030750B2/example-6
- source: US9030750B2
- example: Example 6
- type: microscope objective
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.46
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens". It has 9 elements and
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
| 1 | 10.034 | 2.99 | 1.723 / 38 | element 1, patent surface 20 |
| 2 | -555.043 | 2.99 | 1.583 / 46.4 | element 2, patent surface 19 |
| 3 | 5.441 | 2.61 | air | patent surface 18 |
| 4 | -5.779 | 6.2 | 1.639 / 44.9 | element 3, patent surface 17 |
| 5 | 38.752 | 4.5 | 1.603 / 65.4 | element 4, patent surface 16 |
| 6 | -11.53 | 0.16 | air | patent surface 15 |
| 7 | 55.112 | 4.46 | 1.498 / 82.5 | element 5, patent surface 14 |
| 8 | -12.079 | 1.46 | 1.795 / 28.7 | element 6, patent surface 13 |
| 9 | -21.497 | 0.2 | air | patent surface 12 |
| 10 | infinity | 1.5 | 1.517 / 64.1 | patent surface 11 |
| 11 | infinity | 0.2 | 1.528 / 34.7 | patent surface 10 |
| 12 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 9 |
| 13 | infinity | 0.2 | 1.557 / 50.2 | patent surface 8 |
| 14 | infinity | 1.5 | 1.517 / 64.1 | patent surface 7 |
| 15 | infinity | 0.2 | air | patent surface 6 |
| 16 | 16.598 | 3.58 | 1.603 / 65.4 | element 7, patent surface 5 |
| 17 | -104.559 | 0.46 | air | patent surface 4 |
| 18 | 14.805 | 3.03 | 1.652 / 58.5 | element 8, patent surface 3 |
| 19 | 55.78 | 7.57 | 1.804 / 39.6 | element 9, patent surface 2 |
| 20 | 14.879 | 4.68 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 12 | 0 | 4.55967E-08 | 3.98721E-11 | -1.7441E-13 | 3.52316E-15 | 0 |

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
