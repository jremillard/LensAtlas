# Microscope objective, 11 elements, 4 mm, NA 0.4

- lens: US9366850B2/example-3
- source: US9366850B2
- example: Example 3
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens". It has 11
elements and 1 aspheric surface. The focal length is 4 mm, the numerical aperture on the side of the
specimen 0.4. The printed magnification is 50. One surface between two thin resin layers is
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.2.
- Field: image heights up to 0.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.227 | 0.8 | 1.603 / 65.5 | element 1, patent surface 22 |
| 2 | 3.896 | 1.7 | 1.80518 / 25.4 | element 2, patent surface 21 |
| 3 | 12.85 | 8 | air | patent surface 20 |
| 4 | infinity | 2 | 1.5168 / 64.1 | patent surface 19 |
| 5 | infinity | 0.2 | 1.5276 / 34.7 | patent surface 18 |
| 6 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 17 |
| 7 | infinity | 0.2 | 1.5569 / 50.2 | patent surface 16 |
| 8 | infinity | 2 | 1.5168 / 64.1 | patent surface 15 |
| 9 | infinity | 1 | air | patent surface 14 |
| 10 | -18.157 | 1 | 1.7725 / 49.6 | element 3, patent surface 13 |
| 11 | 15.658 | 5.5 | 1.49782 / 82.5 | element 4, patent surface 12 |
| 12 | -6.48 | 1.2 | 1.76684 / 46.8 | element 5, patent surface 11 |
| 13 | -10.728 | 0.2 | air | patent surface 10 |
| 14 | 256.938 | 4.5 | 1.603 / 65.5 | element 6, patent surface 9 |
| 15 | -13.432 | 1 | 1.744 / 44.8 | element 7, patent surface 8 |
| 16 | 30.745 | 5 | 1.49782 / 82.5 | element 8, patent surface 7 |
| 17 | -22.36 | 0.2 | air | patent surface 6 |
| 18 | 35.44 | 1.2 | 1.7495 / 35.3 | element 9, patent surface 5 |
| 19 | 22 | 5 | 1.49782 / 82.5 | element 10, patent surface 4 |
| 20 | -22.922 | 0.2 | air | patent surface 3 |
| 21 | 17.326 | 2.9 | 1.72916 / 54.7 | element 11, patent surface 2 |
| 22 | 65.565 | 20.5 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 6 | 0 | 6.25E-08 | -3.43765E-11 | 5.81951E-19 | 3.38276E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 20.5 | mm | 0.082 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 4 to 22 |  | 11.435 | mm | 0.0915 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 3 |  | -7.7 | mm | 0.0616 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 50: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 50.
