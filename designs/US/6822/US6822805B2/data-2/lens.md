# Microscope objective, 18 elements, 1.8 mm, NA 0.9

- lens: US6822805B2/data-2
- source: US6822805B2
- example: Data 2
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.2393.
- Field: image heights up to 0.0275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.499 | 2.69 | 1.508551 | element 1, silica |
| 2 | 2.331 | 0.7 | air |  |
| 3 | -2.524 | 0.66 | 1.508551 | element 2, silica |
| 4 | 2.802 | 5.61 | air |  |
| 5 | -426.779 | 2.17 | 1.468033 | element 3, calcium fluorite |
| 6 | -4.065 | 0.58 | air |  |
| 7 | -3.202 | 1.01 | 1.508551 | element 4, silica |
| 8 | 16.068 | 0.2 | air |  |
| 9 | 17.407 | 2.75 | 1.468033 | element 5, calcium fluorite |
| 10 | -8.11 | 0.1 | air |  |
| 11 | 9.505 | 3.98 | 1.468033 | element 6, calcium fluorite |
| 12 | -8.284 | 0.5 | air |  |
| 13 | -6.914 | 1 | 1.508551 | element 7, silica |
| 14 | 11.515 | 0.1 | air |  |
| 15 | 10.956 | 4.57 | 1.468033 | element 8, calcium fluorite |
| 16 | -8.06 | 0.2 | air |  |
| 17 | -7.96 | 1 | 1.508551 | element 9, silica |
| 18 | 14.294 | 0.1 | air |  |
| 19 | 13.042 | 4.14 | 1.468033 | element 10, calcium fluorite |
| 20 | -10.64 | 0.1 | air |  |
| 21 | 32.287 | 1 | 1.508551 | element 11, silica |
| 22 | 6.97 | 0.2 | air |  |
| 23 | 7.044 | 4.39 | 1.468033 | element 12, calcium fluorite |
| 24 | -10.47 | 0.2 | air |  |
| 25 | -9.989 | 0.96 | 1.508551 | element 13, silica |
| 26 | 257.297 | 0.1 | air |  |
| 27 | 11.119 | 0.9 | 1.508551 | element 14, silica |
| 28 | 4.649 | 0.5 | air |  |
| 29 | 5.421 | 2.58 | 1.468033 | element 15, calcium fluorite |
| 30 | -43.577 | 0.1 | air |  |
| 31 | 6.48 | 1.74 | 1.468033 | element 16, calcium fluorite |
| 32 | 12.12 | 0.1 | air |  |
| 33 | 3.752 | 1.83 | 1.468033 | element 17, calcium fluorite |
| 34 | 6.943 | 0.1 | air |  |
| 35 | 1.909 | 1.87 | 1.508551 | element 18, silica |
| 36 | 4.682 | 0.27 | air | to the specimen |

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
