# Microscope objective, 12 elements, 4.005 mm, NA 0.45

- lens: US9134520B2/example-7
- source: US9134520B2
- example: Example 7
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.005
- numerical_aperture: 0.45
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens including a
first lens group with a positive refractive power, a second lens group with a positive refractive
power, and a third lens group having a negative refractive power". It has 12 elements and 1 aspheric
surface. The focal length is 4.005 mm, the numerical aperture on the side of the specimen 0.45. The
printed magnification is 50. One surface between two thin resin layers is diffractive.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.6045.
- Field: image heights up to 0.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.751 | 0.8 | 1.603 / 65.47 | element 1, patent surface 20 |
| 2 | 4.45 | 1.7 | 1.8081 / 22.76 | element 2, patent surface 19 |
| 3 | 12.687 | 12.9 | air | patent surface 18 |
| 4 | -35.143 | 1 | 1.7495 / 35.27 | element 3, patent surface 17 |
| 5 | 16.966 | 6 | 1.43385 / 95.25 | element 4, patent surface 16 |
| 6 | -7.271 | 1.5 | 1.62374 / 47.04 | element 5, patent surface 15 |
| 7 | -13.584 | 0.2 | air | patent surface 14 |
| 8 | 46.301 | 2 | 1.603 / 65.47 | element 6, patent surface 13 |
| 9 | infinity | 0.2 | 1.5276 / 34.71 | patent surface 12 |
| 10 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 11 |
| 11 | infinity | 0.2 | 1.5569 / 50.17 | patent surface 10 |
| 12 | infinity | 5 | 1.5924 / 68.33 | element 7, patent surface 9 |
| 13 | -14.002 | 1 | 1.6134 / 44.27 | element 8, patent surface 8 |
| 14 | 26.714 | 5.2 | 1.43385 / 95.25 | element 9, patent surface 7 |
| 15 | -20.575 | 0.2 | air | patent surface 6 |
| 16 | 41.645 | 1.2 | 1.62374 / 47.04 | element 10, patent surface 5 |
| 17 | 27 | 3.5 | 1.603 / 65.47 | element 11, patent surface 4 |
| 18 | -86.481 | 0.2 | air | patent surface 3 |
| 19 | 17.238 | 3 | 1.7725 / 49.62 | element 12, patent surface 2 |
| 20 | 57.3 | 17.83 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 10 | 0 | 2.12762E-08 | -6.05843E-14 | 1.82066E-16 | 1.96429E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.005 | mm | 0.016 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.83 | mm | 0.0713 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 16 to 20 |  | 19.146 | mm | 0.153 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 15 |  | 51.432 | mm | 0.411 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -7.889 | mm | 0.0631 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 50: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 50.
