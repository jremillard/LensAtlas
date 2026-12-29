# Microscope objective, 12 elements, 1.33 mm, NA 0.9

- lens: US9341832B2/example-3
- source: US9341832B2
- example: Example 3
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens". It has 12
elements and 1 aspheric surface. The focal length is 1.33 mm, the numerical aperture on the side of
the specimen 0.9. The printed magnification is 150. One surface between two thin resin layers is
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.394.
- Field: image heights up to 0.08333.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.986 | 2.2 | 1.785 / 25.6 | element 1, patent surface 25 |
| 2 | -6.681 | 1 | 1.734 / 51.5 | element 2, patent surface 24 |
| 3 | 4.178 | 3 | air | patent surface 23 |
| 4 | -6.151 | 1.7 | 1.517 / 52.4 | element 3, patent surface 22 |
| 5 | 6.151 | 12 | air | patent surface 21 |
| 6 | infinity | 3 | 1.517 / 64.1 | patent surface 20 |
| 7 | infinity | 0.06 | 1.557 / 50.2 | patent surface 19 |
| 8 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 18 |
| 9 | infinity | 0.06 | 1.528 / 34.7 | patent surface 17 |
| 10 | infinity | 2.5 | 1.517 / 64.1 | patent surface 16 |
| 11 | infinity | 0.7 | air | patent surface 15 |
| 12 | 89.173 | 1 | 1.804 / 39.6 | element 4, patent surface 14 |
| 13 | 10.13 | 4.7 | 1.498 / 82.6 | element 5, patent surface 13 |
| 14 | -21.57 | 0.15 | air | patent surface 12 |
| 15 | 14.331 | 6.7 | 1.498 / 82.6 | element 6, patent surface 11 |
| 16 | -12.192 | 1 | 1.673 / 38.2 | element 7, patent surface 10 |
| 17 | 13.3 | 5.6 | 1.498 / 82.6 | element 8, patent surface 9 |
| 18 | -30.758 | 0.2 | air | patent surface 8 |
| 19 | 19.297 | 1.3 | 1.569 / 56 | element 9, patent surface 7 |
| 20 | 12.264 | 6.2 | 1.498 / 82.6 | element 10, patent surface 6 |
| 21 | -27.978 | 0.15 | air | patent surface 5 |
| 22 | 9.566 | 2.9 | 1.603 / 65.5 | element 11, patent surface 4 |
| 23 | 18.2 | 0.15 | air | patent surface 3 |
| 24 | 5.03 | 3.5 | 1.804 / 39.6 | element 12, patent surface 2 |
| 25 | 5.29 | 2.95 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 8 | 0 | 7.3529E-08 | -1.2704E-09 | 3.6213E-11 | -1.4394E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.00532 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.95 | mm | 0.0118 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 19 to 25 |  | 7.7 | mm | 0.0616 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 6 to 18 |  | 33 | mm | 0.264 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 5 |  | -4.8 | mm | 0.051 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 150: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- **Doubtful value** `f` (calculated 1.33543): the printed radii and thicknesses have few digits.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 150.
