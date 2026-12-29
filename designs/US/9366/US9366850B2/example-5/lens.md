# Microscope objective, 15 elements, 2 mm, NA 0.6

- lens: US9366850B2/example-5
- source: US9366850B2
- example: Example 5
- type: microscope objective
- elements: 15
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens". It has 15
elements and 1 aspheric surface. The focal length is 2 mm, the numerical aperture on the side of the
specimen 0.6. The printed magnification is 100. One surface between two thin resin layers is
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.4.
- Field: image heights up to 0.125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.255 | 0.7 | 1.6935 / 53.2 | element 1, patent surface 29 |
| 2 | 2.816 | 1.8 | 1.84666 / 23.8 | element 2, patent surface 28 |
| 3 | -8.297 | 1 | 1.8044 / 39.6 | element 3, patent surface 27 |
| 4 | 8.906 | 1 | air | patent surface 26 |
| 5 | infinity | 4.2 | air | patent surface 25 |
| 6 | -6.922 | 1 | 1.64769 / 33.7 | element 4, patent surface 24 |
| 7 | 19.133 | 3.5 | 1.43425 / 95 | element 5, patent surface 23 |
| 8 | -4.721 | 1.3 | 1.6935 / 53.2 | element 6, patent surface 22 |
| 9 | -7.371 | 0.2 | air | patent surface 21 |
| 10 | infinity | 3 | 1.5168 / 63.9 | patent surface 20 |
| 11 | infinity | 0.06 | 1.5569 / 50.2 | patent surface 19 |
| 12 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 18 |
| 13 | infinity | 0.06 | 1.5276 / 34.7 | patent surface 17 |
| 14 | infinity | 2.5 | 1.5168 / 63.9 | patent surface 16 |
| 15 | infinity | 1.2 | air | patent surface 15 |
| 16 | -35.407 | 1 | 1.72342 / 38 | element 7, patent surface 14 |
| 17 | 45.081 | 3.8 | 1.49782 / 82.6 | element 8, patent surface 13 |
| 18 | -18.233 | 0.2 | air | patent surface 12 |
| 19 | 618.196 | 1.2 | 1.72342 / 37.9 | element 9, patent surface 11 |
| 20 | 18.566 | 5.3 | 1.603 / 65.4 | element 10, patent surface 10 |
| 21 | -38.948 | 0.1 | air | patent surface 9 |
| 22 | 35.04 | 5 | 1.49782 / 82.6 | element 11, patent surface 8 |
| 23 | -26.659 | 1.2 | 1.6134 / 44.3 | element 12, patent surface 7 |
| 24 | 46.563 | 5 | 1.49782 / 82.6 | element 13, patent surface 6 |
| 25 | -30.812 | 0.1 | air | patent surface 5 |
| 26 | 22.632 | 3.8 | 1.5924 / 68.3 | element 14, patent surface 4 |
| 27 | 500 | 0.1 | air | patent surface 3 |
| 28 | 11.479 | 3.2 | 1.72916 / 54.6 | element 15, patent surface 2 |
| 29 | 19 | 12.18 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 12 | -1 | 6.66667E-08 | -8.55266E-12 | 7.1325E-14 | -8.32008E-18 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12.18 | mm | 0.0487 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 10 to 29 |  | 11.76 | mm | 0.0941 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 9 |  | -3.8 | mm | 0.051 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 100.
