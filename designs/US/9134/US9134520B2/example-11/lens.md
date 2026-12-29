# Microscope objective, 9 elements, 9.962 mm, NA 0.45

- lens: US9134520B2/example-11
- source: US9134520B2
- example: Example 11
- type: microscope objective
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.962
- numerical_aperture: 0.45
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens including a
first lens group with a positive refractive power, a second lens group with a positive refractive
power, and a third lens group having a negative refractive power". It has 9 elements and 1 aspheric
surface. The focal length is 9.962 mm, the numerical aperture on the side of the specimen 0.45. The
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.9658.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.143 | 2.8 | 1.51742 / 52.3 | element 1, patent surface 20 |
| 2 | 14.581 | 3.7 | 1.74077 / 27.8 | element 2, patent surface 19 |
| 3 | 550.436 | 15.83 | air | patent surface 18 |
| 4 | 1177.04 | 1 | 1.66755 / 42 | element 3, patent surface 17 |
| 5 | 18.485 | 5.1 | 1.49782 / 82.6 | element 4, patent surface 16 |
| 6 | -30.634 | 0.2 | air | patent surface 15 |
| 7 | infinity | 1.5 | 1.5168 / 64.1 | patent surface 14 |
| 8 | infinity | 0.2 | 1.5276 / 34.7 | patent surface 13 |
| 9 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 12 |
| 10 | infinity | 0.2 | 1.5569 / 50.2 | patent surface 11 |
| 11 | infinity | 1.5 | 1.5168 / 64.1 | patent surface 10 |
| 12 | infinity | 0.2 | air | patent surface 9 |
| 13 | 93.183 | 4.5 | 1.49782 / 82.6 | element 5, patent surface 8 |
| 14 | -18.663 | 1 | 1.64769 / 33.8 | element 6, patent surface 7 |
| 15 | -51.899 | 0.3 | air | patent surface 6 |
| 16 | 24.083 | 3.65 | 1.49782 / 82.6 | element 7, patent surface 5 |
| 17 | -1362.063 | 0.2 | air | patent surface 4 |
| 18 | 12.975 | 5.46 | 1.6516 / 58.5 | element 8, patent surface 3 |
| 19 | 89.546 | 8.8 | 1.5927 / 35.3 | element 9, patent surface 2 |
| 20 | 13.2 | 5.561 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 9 | 0 | 2.5E-08 | -1.32542E-13 | 2.23241E-16 | 1.44998E-18 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.962 | mm | 0.0398 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.561 | mm | 0.0222 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 13 to 20 |  | 15.459 | mm | 0.124 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 12 |  | 116.019 | mm | 0.928 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -36.215 | mm | 0.29 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 20.
