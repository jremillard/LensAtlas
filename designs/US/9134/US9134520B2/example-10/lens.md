# Microscope objective, 10 elements, 10.03 mm, NA 0.75

- lens: US9134520B2/example-10
- source: US9134520B2
- example: Example 10
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.03
- numerical_aperture: 0.75
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens including a
first lens group with a positive refractive power, a second lens group with a positive refractive
power, and a third lens group having a negative refractive power". It has 10 elements and 1 aspheric
surface. The focal length is 10.03 mm, the numerical aperture on the side of the specimen 0.75. The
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.045.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.348 | 1.15 | 1.51742 / 52.3 | element 1, patent surface 18 |
| 2 | 41.588 | 4.6 | 1.71736 / 29.5 | element 2, patent surface 17 |
| 3 | -24.623 | 14.8 | air | patent surface 16 |
| 4 | -166.877 | 1.2 | 1.7552 / 27.5 | element 3, patent surface 15 |
| 5 | 26.099 | 3.8 | 1.603 / 65.5 | element 4, patent surface 14 |
| 6 | infinity | 0.2 | 1.5276 / 34.7 | patent surface 13 |
| 7 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 12 |
| 8 | infinity | 0.2 | 1.5569 / 50.2 | patent surface 11 |
| 9 | infinity | 4 | 1.5168 / 64.1 | element 5, patent surface 10 |
| 10 | -57.175 | 0.15 | air | patent surface 9 |
| 11 | 24.188 | 7.65 | 1.49782 / 82.5 | element 6, patent surface 8 |
| 12 | -17.138 | 1.5 | 1.6134 / 44.3 | element 7, patent surface 7 |
| 13 | 21.131 | 5.3 | 1.49782 / 82.5 | element 8, patent surface 6 |
| 14 | -93.917 | 0.15 | air | patent surface 5 |
| 15 | 15.368 | 5.4 | 1.49782 / 82.5 | element 9, patent surface 4 |
| 16 | 494.981 | 0.15 | air | patent surface 3 |
| 17 | 8.542 | 10 | 1.72916 / 54.7 | element 10, patent surface 2 |
| 18 | 5.203 | 1.426 | air | patent surface 1 |
| 19 | infinity | 0.17 | 1.52216 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.6667E-08 | -3.83938E-14 | 1.86752E-16 | 6.20047E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.03 | mm | 0.0401 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 11 to 18 |  | 11.913 | mm | 0.0953 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 10 |  | -2083.794 | mm | 16.7 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -842.747 | mm | 6.74 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 20.
