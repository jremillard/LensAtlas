# Microscope objective, 10 elements, 3.967 mm, NA 0.8

- lens: US9134520B2/example-2
- source: US9134520B2
- example: Example 2
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.967
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens including a
first lens group with a positive refractive power, a second lens group with a positive refractive
power, and a third lens group having a negative refractive power". It has 10 elements and 1 aspheric
surface. The focal length is 3.967 mm, the numerical aperture on the side of the specimen 0.8. The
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.3472.
- Field: image heights up to 0.256.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.383 | 2.9 | 1.75692 / 31.6 | element 1, patent surface 18 |
| 2 | 13 | 3.7 | 1.84666 / 23.8 | element 2, patent surface 17 |
| 3 | -17.77 | 28.2 | air | patent surface 16 |
| 4 | 49.958 | 4 | 1.49782 / 82.5 | element 3, patent surface 15 |
| 5 | -12.389 | 1.2 | 1.66755 / 42 | element 4, patent surface 14 |
| 6 | 10.999 | 3 | 1.49782 / 82.5 | element 5, patent surface 13 |
| 7 | infinity | 0.2 | 1.5276 / 34.7 | patent surface 12 |
| 8 | infinity | 0 | 10001 / -3.453 | asphere, diffractive layer, patent surface 11 |
| 9 | infinity | 0.2 | 1.5569 / 50.2 | patent surface 10 |
| 10 | infinity | 1.3 | 1.5168 / 64.1 | element 6, patent surface 9 |
| 11 | -36.594 | 0.2 | air | patent surface 8 |
| 12 | 12.303 | 5.9 | 1.49782 / 82.5 | element 7, patent surface 7 |
| 13 | -15.062 | 1.3 | 1.79504 / 28.7 | element 8, patent surface 6 |
| 14 | -49.789 | 0.2 | air | patent surface 5 |
| 15 | 11.202 | 5.5 | 1.49782 / 82.5 | element 9, patent surface 4 |
| 16 | 79.653 | 0.1 | air | patent surface 3 |
| 17 | 4.398 | 4.3 | 1.90265 / 35.7 | element 10, patent surface 2 |
| 18 | 2.722 | 1.71 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.92088E-08 | -1.20938E-13 | 1.83902E-16 | 3.40027E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.967 | mm | 0.0159 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 12 to 18 |  | 7.289 | mm | 0.0583 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 11 |  | -306.768 | mm | 2.45 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -50.628 | mm | 0.405 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Distance of 1.71 after the last surface: the paraxial focus is at 1.7017. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 50: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.8 at a magnification of 50.
