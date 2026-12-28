# Microscope objective, 13 elements, 57 mm, NA 0.3

- lens: US10754127B2/table-1
- source: US10754127B2
- example: Table 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by ZHEJIANG UNIVERSITY from the patent "Micro-objective lens and
high-resolution broadband imaging system with such micro-objective lens". It has 13 elements with
spherical surfaces only. The focal length is 57 mm, the numerical aperture on the side of the
specimen 0.3. The printed magnification is 35.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not read here. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 34.229.
- Field: not read here.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.5 | 13.25 | 1.671024 | element 1, patent surface 24 |
| 2 | -3200 | 1 | air | patent surface 23 |
| 3 | 69.98 | 15.6 | 1.739999 | element 2, patent surface 22 |
| 4 | 150.714 | 31.92 | air | patent surface 21 |
| 5 | 222.59 | 4 | 1.746931 | element 3, patent surface 20 |
| 6 | 26.42 | 30.5 | air | patent surface 19 |
| 7 | -336.84 | 25 | 1.612934 | element 4, patent surface 18 |
| 8 | 38.68 | 8.12 | air | patent surface 17 |
| 9 | 50.35 | 19.8 | 1.671024 | element 5, patent surface 16 |
| 10 | -44.253 | 0.5 | air | patent surface 15 |
| 11 | infinity | 0.5 | air | patent surface 14 |
| 12 | 89.77 | 7.3 | 1.656913 | element 6, patent surface 13 |
| 13 | -30.2 | 2.5 | 1.805181 | element 7, patent surface 12 |
| 14 | 32.214 | 1.57 | air | patent surface 11 |
| 15 | 36.85 | 10.4 | 1.656913 | element 8, patent surface 10 |
| 16 | -24.21 | 25 | 1.805181 | element 9, patent surface 9 |
| 17 | 89 | 1 | air | patent surface 8 |
| 18 | 122 | 29.9 | 1.846663 | element 10, patent surface 7 |
| 19 | -55.534 | 0.3 | air | patent surface 6 |
| 20 | 52.986 | 3.1 | 1.746931 | element 11, patent surface 5 |
| 21 | 26.89 | 10.5 | 1.846663 | element 12, patent surface 4 |
| 22 | 114.485 | 0.5 | air | patent surface 3 |
| 23 | 21.8 | 6.3 | 1.846663 | element 13, patent surface 2 |
| 24 | 17.039 | 19.462 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57 | mm | 0.51 | printed | table or the text next to it |

## Printed but not compared

- Distance of 19.462 after the last surface: the paraxial focus is at 18.348. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 35: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The cover glass before the lens (0.7 mm, index 1.516798) and the splitter plate and mirrors behind
  it are left out here. They are flat and do not change the focal length.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
