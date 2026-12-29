# Microscope objective, 18 elements, 1.8 mm, NA 0.95

- lens: US6822805B2/data-5
- source: US6822805B2
- example: Data 5
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 0.95
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens". It has 18 elements
with spherical surfaces only. The focal length is 1.8 mm, the numerical aperture on the side of the
specimen 0.95.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 248 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.4175.
- Field: image heights up to 0.0275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.999 | 3.49 | 1.508551 | element 1, silica |
| 2 | 2.601 | 0.7 | air |  |
| 3 | -2.257 | 2.21 | 1.468033 | element 2, calcium fluorite |
| 4 | 7.833 | 14.27 | air |  |
| 5 | 89.945 | 3.81 | 1.468033 | element 3, calcium fluorite |
| 6 | -7.157 | 0.9 | air |  |
| 7 | -5.196 | 2.06 | 1.508551 | element 4, silica |
| 8 | 11.625 | 0.46 | air |  |
| 9 | 14.552 | 3.53 | 1.468033 | element 5, calcium fluorite |
| 10 | -13.95 | 0.1 | air |  |
| 11 | 13.156 | 5.02 | 1.468033 | element 6, calcium fluorite |
| 12 | -11.858 | 0.92 | air |  |
| 13 | -9.065 | 1.23 | 1.508551 | element 7, silica |
| 14 | 17.345 | 0.3 | air |  |
| 15 | 18.583 | 6.37 | 1.468033 | element 8, calcium fluorite |
| 16 | -11.733 | 0.1 | air |  |
| 17 | -19.866 | 1.62 | 1.508551 | element 9, silica |
| 18 | 15.029 | 0.3 | air |  |
| 19 | 15.409 | 6.34 | 1.468033 | element 10, calcium fluorite |
| 20 | -14.071 | 0.1 | air |  |
| 21 | -285.035 | 1 | 1.508551 | element 11, silica |
| 22 | 9.294 | 0.22 | air |  |
| 23 | 9.444 | 5.8 | 1.468033 | element 12, calcium fluorite |
| 24 | -14.005 | 0.3 | air |  |
| 25 | -13.218 | 0.98 | 1.508551 | element 13, silica |
| 26 | -95.141 | 0.1 | air |  |
| 27 | 12.218 | 1.21 | 1.508551 | element 14, silica |
| 28 | 5.923 | 0.85 | air |  |
| 29 | 7.454 | 3.24 | 1.468033 | element 15, calcium fluorite |
| 30 | -32.832 | 0.1 | air |  |
| 31 | 9.475 | 2.14 | 1.468033 | element 16, calcium fluorite |
| 32 | 20.47 | 0.1 | air |  |
| 33 | 4.085 | 2.26 | 1.468033 | element 17, calcium fluorite |
| 34 | 6.056 | 0.1 | air |  |
| 35 | 2.38 | 2.21 | 1.508551 | element 18, silica |
| 36 | 6.474 | 0.27 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.27 | mm | 0.0051 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints a field number of 5.5 and a magnification of 100.
