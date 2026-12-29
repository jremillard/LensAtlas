# Microscope objective, 10 elements, 10.076 mm, NA 0.35

- lens: US9134520B2/example-6
- source: US9134520B2
- example: Example 6
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.076
- numerical_aperture: 0.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens including a
first lens group with a positive refractive power, a second lens group with a positive refractive
power, and a third lens group having a negative refractive power". It has 10 elements and 1 aspheric
surface. The focal length is 10.076 mm, the numerical aperture on the side of the specimen 0.35. The
printed magnification is 20. One surface between two thin resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.0532.
- Field: image heights up to 0.62.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.185 | 1 | 1.72916 / 54.66 | element 1, patent surface 18 |
| 2 | 9.4 | 2 | 1.84666 / 23.78 | element 2, patent surface 17 |
| 3 | 35.297 | 12 | air | patent surface 16 |
| 4 | -46.452 | 1.4 | 1.72342 / 37.94 | element 3, patent surface 15 |
| 5 | 58.825 | 3.8 | 1.49782 / 82.52 | element 4, patent surface 14 |
| 6 | -20.449 | 0.2 | air | patent surface 13 |
| 7 | -316.639 | 2 | 1.5168 / 64.12 | element 5, patent surface 12 |
| 8 | infinity | 0.2 | 1.5276 / 34.71 | patent surface 11 |
| 9 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 10 |
| 10 | infinity | 0.2 | 1.5569 / 50.17 | patent surface 9 |
| 11 | infinity | 4.1 | 1.49782 / 82.52 | element 6, patent surface 8 |
| 12 | -16.131 | 1.3 | 1.75692 / 31.59 | element 7, patent surface 7 |
| 13 | -26.111 | 0.2 | air | patent surface 6 |
| 14 | 44.046 | 1.2 | 1.71736 / 29.52 | element 8, patent surface 5 |
| 15 | 25.699 | 4.7 | 1.49782 / 82.52 | element 9, patent surface 4 |
| 16 | -46.962 | 0.2 | air | patent surface 3 |
| 17 | 22.783 | 3 | 1.755 / 52.29 | element 10, patent surface 2 |
| 18 | 100 | 25.95 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 9 | 0 | 2.77779E-08 | -5.65073E-14 | 2.12592E-16 | 1.96429E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.076 | mm | 0.0403 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 25.95 | mm | 0.104 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 14 to 18 |  | 23.106 | mm | 0.185 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 13 |  | 52.842 | mm | 0.423 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -12.744 | mm | 0.102 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.4 at a magnification of 20.
