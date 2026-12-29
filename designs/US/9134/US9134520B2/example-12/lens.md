# Microscope objective, 5 elements, 20.015 mm, NA 0.25

- lens: US9134520B2/example-12
- source: US9134520B2
- example: Example 12
- type: microscope objective
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.015
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens including a
first lens group with a positive refractive power, a second lens group with a positive refractive
power, and a third lens group having a negative refractive power". It has 5 elements and 1 aspheric
surface. The focal length is 20.015 mm, the numerical aperture on the side of the specimen 0.25. The
printed magnification is 10. One surface between two thin resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.008.
- Field: image heights up to 1.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.14 | 2.65 | 1.51823 / 58.9 | element 1, patent surface 14 |
| 2 | 180.667 | 3.3 | 1.56883 / 56.3 | element 2, patent surface 13 |
| 3 | -13.519 | 14.9 | air | patent surface 12 |
| 4 | infinity | 1.5 | 1.5168 / 64.1 | patent surface 11 |
| 5 | infinity | 0.2 | 1.5276 / 34.7 | patent surface 10 |
| 6 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 9 |
| 7 | infinity | 0.2 | 1.5569 / 50.2 | patent surface 8 |
| 8 | infinity | 1.5 | 1.5168 / 64.1 | patent surface 7 |
| 9 | infinity | 0.3 | air | patent surface 6 |
| 10 | 39.626 | 4.5 | 1.60311 / 60.7 | element 3, patent surface 5 |
| 11 | -40.984 | 0.75 | air | patent surface 4 |
| 12 | 15.779 | 3.05 | 1.603 / 65.5 | element 4, patent surface 3 |
| 13 | -36.02 | 9.7 | 1.80384 / 33.9 | element 5, patent surface 2 |
| 14 | 20 | 11.6 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.16667E-08 | -1.32746E-13 | 2.17799E-16 | 1.31199E-18 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.015 | mm | 0.0801 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.6 | mm | 0.051 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 10 to 14 |  | 24.397 | mm | 0.195 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 9 |  | 1200.063 | mm | 9.6 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -2110.168 | mm | 16.9 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 10.
