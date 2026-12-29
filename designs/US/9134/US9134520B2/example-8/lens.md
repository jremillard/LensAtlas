# Microscope objective, 16 elements, 2.003 mm, NA 0.7

- lens: US9134520B2/example-8
- source: US9134520B2
- example: Example 8
- type: microscope objective
- elements: 16
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.003
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens including a
first lens group with a positive refractive power, a second lens group with a positive refractive
power, and a third lens group having a negative refractive power". It has 16 elements and 1 aspheric
surface. The focal length is 2.003 mm, the numerical aperture on the side of the specimen 0.7. The
printed magnification is 100. One surface between two thin resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.8042.
- Field: image heights up to 0.125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.858 | 0.7 | 1.6134 / 44.26 | element 1, patent surface 26 |
| 2 | 3.931 | 2 | 1.80518 / 25.43 | element 2, patent surface 25 |
| 3 | -5.609 | 0.8 | 1.713 / 53.89 | element 3, patent surface 24 |
| 4 | 7.015 | 10.5 | air | patent surface 23 |
| 5 | -11.538 | 1 | 1.6134 / 44.27 | element 4, patent surface 22 |
| 6 | 13.696 | 5.3 | 1.49782 / 82.52 | element 5, patent surface 21 |
| 7 | -5.909 | 1.65 | 1.72047 / 34.71 | element 6, patent surface 20 |
| 8 | -12.594 | 0.2 | air | patent surface 19 |
| 9 | -110.8 | 1 | 1.6727 / 32.11 | element 7, patent surface 18 |
| 10 | 29.639 | 4.7 | 1.49782 / 82.52 | element 8, patent surface 17 |
| 11 | -20.683 | 0.2 | air | patent surface 16 |
| 12 | -2747.644 | 5 | 1.49782 / 82.52 | element 9, patent surface 15 |
| 13 | -17.614 | 1.2 | 1.6134 / 44.27 | element 10, patent surface 14 |
| 14 | 27 | 3.2 | 1.49782 / 82.52 | element 11, patent surface 13 |
| 15 | infinity | 0.2 | 1.5276 / 34.71 | patent surface 12 |
| 16 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 11 |
| 17 | infinity | 0.2 | 1.5569 / 50.17 | patent surface 10 |
| 18 | infinity | 3 | 1.603 / 65.47 | element 12, patent surface 9 |
| 19 | -28.628 | 0.1 | air | patent surface 8 |
| 20 | 28.903 | 1.4 | 1.6134 / 44.26 | element 13, patent surface 7 |
| 21 | 19 | 5.8 | 1.49782 / 82.52 | element 14, patent surface 6 |
| 22 | -37 | 0.1 | air | patent surface 5 |
| 23 | 15.323 | 3.65 | 1.49782 / 82.52 | element 15, patent surface 4 |
| 24 | 35.273 | 0.1 | air | patent surface 3 |
| 25 | 8.907 | 3.05 | 1.788 / 47.38 | element 16, patent surface 2 |
| 26 | 12.14 | 8.824 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 16 | 0 | 2.5E-08 | -6.08882E-14 | 2.46978E-16 | 1.96414E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.003 | mm | 0.00801 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.824 | mm | 0.0353 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 20 to 26 |  | 12.897 | mm | 0.103 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 5 to 19 |  | 117.192 | mm | 0.938 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 4 |  | -6.687 | mm | 0.0535 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 100.
