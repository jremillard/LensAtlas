# Microscope objective, 10 elements, 4 mm, NA 0.8

- lens: US9341832B2/table-3
- source: US9341832B2
- example: Table 3
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens". It has 10
elements and 1 aspheric surface. The focal length is 4 mm, the numerical aperture on the side of the
specimen 0.8. The printed magnification is 50. One surface between two thin resin layers is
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.4.
- Field: image heights up to 0.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.27 | 1.25 | 1.517 / 52.3 | element 1, patent surface 21 |
| 2 | 9.076 | 2.7 | 1.717 / 29.5 | element 2, patent surface 20 |
| 3 | -12.651 | 1.7 | 1.652 / 58.5 | element 3, patent surface 19 |
| 4 | 67.221 | 16.1 | air | patent surface 18 |
| 5 | infinity | 3 | 1.517 / 64.1 | patent surface 17 |
| 6 | infinity | 0.06 | 1.557 / 50.2 | patent surface 16 |
| 7 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 15 |
| 8 | infinity | 0.06 | 1.528 / 34.7 | patent surface 14 |
| 9 | infinity | 2.5 | 1.517 / 64.1 | patent surface 13 |
| 10 | infinity | 3 | air | patent surface 12 |
| 11 | 32.895 | 5.6 | 1.498 / 82.5 | element 4, patent surface 11 |
| 12 | -9.973 | 1.2 | 1.738 / 32.3 | element 5, patent surface 10 |
| 13 | 17.9 | 5.35 | 1.64 / 60.1 | element 6, patent surface 9 |
| 14 | -30.992 | 0.2 | air | patent surface 8 |
| 15 | 16.869 | 8 | 1.498 / 82.5 | element 7, patent surface 7 |
| 16 | -12.61 | 1.1 | 1.517 / 52.4 | element 8, patent surface 6 |
| 17 | -85.133 | 0.2 | air | patent surface 5 |
| 18 | 12.9 | 4 | 1.603 / 65.5 | element 9, patent surface 4 |
| 19 | 47.354 | 0.2 | air | patent surface 3 |
| 20 | 5.421 | 4 | 1.903 / 35.7 | element 10, patent surface 2 |
| 21 | 4.22 | 3.38 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 7 | 0 | 5.9524E-08 | -3.8419E-10 | 4.8802E-12 | -6.5871E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 3.38 | mm | 0.0135 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 15 to 21 |  | 9.2 | mm | 0.0736 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 5 to 14 |  | 114.2 | mm | 0.914 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 4 |  | -22.4 | mm | 0.179 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 50: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 50.
