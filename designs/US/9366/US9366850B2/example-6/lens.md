# Microscope objective, 9 elements, 10 mm, NA 0.3

- lens: US9366850B2/example-6
- source: US9366850B2
- example: Example 6
- type: microscope objective
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens". It has 9
elements and 1 aspheric surface. The focal length is 10 mm, the numerical aperture on the side of
the specimen 0.3. The printed magnification is 20. One surface between two thin resin layers is
diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.751 | 1 | 1.564 / 60.7 | element 1, patent surface 20 |
| 2 | 6.601 | 1.8 | 1.847 / 23.8 | element 2, patent surface 19 |
| 3 | 12.767 | 3.3 | air | patent surface 18 |
| 4 | -8.351 | 1 | 1.804 / 46.6 | element 3, patent surface 17 |
| 5 | 80.027 | 2.9 | 1.548 / 45.5 | element 4, patent surface 16 |
| 6 | -11.035 | 0.8 | air | patent surface 15 |
| 7 | infinity | 2.8 | 1.517 / 63.9 | patent surface 14 |
| 8 | infinity | 0.1 | 1.528 / 34.7 | patent surface 13 |
| 9 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 12 |
| 10 | infinity | 0.1 | 1.557 / 50.2 | patent surface 11 |
| 11 | infinity | 2.8 | 1.517 / 63.9 | patent surface 10 |
| 12 | infinity | 0.5 | air | patent surface 9 |
| 13 | 289.941 | 1 | 1.801 / 34.9 | element 5, patent surface 8 |
| 14 | 26.174 | 4.9 | 1.498 / 82.6 | element 6, patent surface 7 |
| 15 | -18.895 | 0.2 | air | patent surface 6 |
| 16 | 66.292 | 4.9 | 1.498 / 82.6 | element 7, patent surface 5 |
| 17 | -16.78 | 1 | 1.785 / 25.6 | element 8, patent surface 4 |
| 18 | -27.256 | 0.2 | air | patent surface 3 |
| 19 | 29.86 | 3.6 | 1.713 / 54 | element 9, patent surface 2 |
| 20 | -82.361 | 30.66 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 9 | 0 | 5.5E-08 | -3.45643E-10 | 6.04217E-12 | -4.24525E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 30.66 | mm | 0.123 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 7 to 20 |  | 15.1 | mm | 0.121 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 6 |  | -8.1 | mm | 0.0648 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 20.
