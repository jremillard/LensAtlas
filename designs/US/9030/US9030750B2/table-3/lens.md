# Microscope objective, 15 elements, 3.33 mm, NA 1.4

- lens: US9030750B2/table-3
- source: US9030750B2
- example: Table 3
- type: microscope objective
- elements: 15
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens". It has 15 elements and
1 aspheric surface. The focal length is 3.33 mm, the numerical aperture on the side of the specimen
1.4. The printed magnification is 60. It is an immersion objective. One surface between two thin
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.324.
- Field: image heights up to 0.2083.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.677 | 3.3 | 1.717 / 29.5 | element 1, patent surface 27 |
| 2 | 38.524 | 3.9 | 1.67 / 57.3 | element 2, patent surface 26 |
| 3 | 4.601 | 2.83 | air | patent surface 25 |
| 4 | -4.373 | 7.2 | 1.816 / 46.6 | element 3, patent surface 24 |
| 5 | 53.913 | 5.5 | 1.62 / 60.3 | element 4, patent surface 23 |
| 6 | -9.179 | 0.2 | air | patent surface 22 |
| 7 | -44.159 | 1 | 1.816 / 46.6 | element 5, patent surface 21 |
| 8 | 24.737 | 4.51 | 1.498 / 82.5 | element 6, patent surface 20 |
| 9 | -20.928 | 0.2 | air | patent surface 19 |
| 10 | 17.313 | 7.71 | 1.498 / 82.5 | element 7, patent surface 18 |
| 11 | -14.028 | 1 | 1.816 / 46.6 | element 8, patent surface 17 |
| 12 | infinity | 0.2 | 1.528 / 34.7 | patent surface 16 |
| 13 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 15 |
| 14 | infinity | 0.2 | 1.557 / 50.2 | patent surface 14 |
| 15 | infinity | 1 | 1.517 / 64.1 | patent surface 13 |
| 16 | infinity | 0.1 | air | patent surface 12 |
| 17 | 17.877 | 7.8 | 1.498 / 82.5 | element 9, patent surface 11 |
| 18 | -17.427 | 1 | 1.72 / 34.7 | element 10, patent surface 10 |
| 19 | -269.06 | 0.1 | air | patent surface 9 |
| 20 | 13.988 | 8 | 1.498 / 82.5 | element 11, patent surface 8 |
| 21 | -17.41 | 1.01 | 1.517 / 52.4 | element 12, patent surface 7 |
| 22 | 90.644 | 0.12 | air | patent surface 6 |
| 23 | 6.752 | 3.71 | 1.652 / 58.5 | element 13, patent surface 5 |
| 24 | 10.382 | 0.12 | air | patent surface 4 |
| 25 | 3.538 | 3.37 | 2.003 / 28.3 | element 14, patent surface 3 |
| 26 | 1.261 | 0.65 | 1.518 / 59 | element 15, patent surface 2 |
| 27 | infinity | 0.14 | 1.515 / 41.4 | patent surface 1, immersion oil |
| 28 | infinity | 0.17 | 1.522 | cover glass, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 13 | 0 | 1.92301E-08 | -1.018E-10 | 3.71803E-13 | 4.33291E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 60.
