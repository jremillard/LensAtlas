# Microscope objective, 18 elements, 1.8 mm, NA 0.9

- lens: US6822805B2/data-1
- source: US6822805B2
- example: Data 1
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 0.9
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens". It has 18 elements
with spherical surfaces only. The focal length is 1.8 mm, the numerical aperture on the side of the
specimen 0.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 248 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.2492.
- Field: image heights up to 0.0275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.526 | 2.53 | 1.508551 | element 1, silica |
| 2 | 2.11 | 0.7 | air |  |
| 3 | -2.503 | 0.7 | 1.468033 | element 2, calcium fluorite |
| 4 | 3.929 | 5.21 | air |  |
| 5 | infinity | 2.79 | 1.468033 | element 3, calcium fluorite |
| 6 | -4.1 | 0.59 | air |  |
| 7 | -3.179 | 1 | 1.508551 | element 4, silica |
| 8 | 13.25 | 0.21 | air |  |
| 9 | 14.513 | 2.79 | 1.468033 | element 5, calcium fluorite |
| 10 | -8.069 | 0.14 | air |  |
| 11 | 9.175 | 4.02 | 1.468033 | element 6, calcium fluorite |
| 12 | -8.107 | 0.47 | air |  |
| 13 | -6.806 | 1 | 1.508551 | element 7, silica |
| 14 | 9.394 | 0.21 | air |  |
| 15 | 9.73 | 4.65 | 1.468033 | element 8, calcium fluorite |
| 16 | -7.998 | 0.11 | air |  |
| 17 | -8.397 | 1 | 1.508551 | element 9, silica |
| 18 | 13.99 | 0.1 | air |  |
| 19 | 12.513 | 4.04 | 1.468033 | element 10, calcium fluorite |
| 20 | -10.732 | 0.1 | air |  |
| 21 | 35.892 | 1 | 1.508551 | element 11, silica |
| 22 | 6.835 | 0.2 | air |  |
| 23 | 6.916 | 4.2 | 1.468033 | element 12, calcium fluorite |
| 24 | -10.627 | 0.21 | air |  |
| 25 | -10.072 | 0.96 | 1.508551 | element 13, silica |
| 26 | 101.798 | 0.1 | air |  |
| 27 | 10.53 | 0.9 | 1.508551 | element 14, silica |
| 28 | 4.509 | 0.53 | air |  |
| 29 | 5.379 | 2.58 | 1.468033 | element 15, calcium fluorite |
| 30 | -51.505 | 0.1 | air |  |
| 31 | 6.736 | 1.74 | 1.468033 | element 16, calcium fluorite |
| 32 | 17.567 | 0.1 | air |  |
| 33 | 4.099 | 1.82 | 1.468033 | element 17, calcium fluorite |
| 34 | 9.003 | 0.1 | air |  |
| 35 | 1.883 | 1.87 | 1.508551 | element 18, silica |
| 36 | 5.293 | 0.26 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.26 | mm | 0.0051 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 21 and 25 of the patent have lost their minus signs in the printed table. With the signs
  of the same surfaces of the other examples the focal length and the back focus are as printed.
- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints a field number of 5.5 and a magnification of 100.
