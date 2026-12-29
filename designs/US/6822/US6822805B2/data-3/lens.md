# Microscope objective, 18 elements, 1.8 mm, NA 0.9

- lens: US6822805B2/data-3
- source: US6822805B2
- example: Data 3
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.2371.
- Field: image heights up to 0.0275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.496 | 2.69 | 1.508551 | element 1, silica |
| 2 | 2.418 | 0.82 | air |  |
| 3 | -2.299 | 0.66 | 1.508551 | element 2, silica |
| 4 | 2.936 | 5.51 | air |  |
| 5 | 2722.214 | 2.17 | 1.468033 | element 3, calcium fluorite |
| 6 | -3.96 | 0.57 | air |  |
| 7 | -3.118 | 1.01 | 1.508551 | element 4, silica |
| 8 | 14.995 | 0.2 | air |  |
| 9 | 16.088 | 2.75 | 1.468033 | element 5, calcium fluorite |
| 10 | -7.926 | 0.1 | air |  |
| 11 | 8.475 | 3.98 | 1.468033 | element 6, calcium fluorite |
| 12 | -8.753 | 0.47 | air |  |
| 13 | -7.219 | 1 | 1.508551 | element 7, silica |
| 14 | 8.794 | 0.2 | air |  |
| 15 | 9.061 | 4.57 | 1.468033 | element 8, calcium fluorite |
| 16 | -7.793 | 0.1 | air |  |
| 17 | -7.886 | 1 | 1.508551 | element 9, silica |
| 18 | 12.013 | 0.1 | air |  |
| 19 | 11.073 | 4.14 | 1.468033 | element 10, calcium fluorite |
| 20 | -11.196 | 0.1 | air |  |
| 21 | 45.342 | 1 | 1.508551 | element 11, silica |
| 22 | 6.501 | 0.2 | air |  |
| 23 | 6.592 | 4.39 | 1.468033 | element 12, calcium fluorite |
| 24 | -9.218 | 0.2 | air |  |
| 25 | -8.802 | 0.96 | 1.508551 | element 13, silica |
| 26 | 67.692 | 0.1 | air |  |
| 27 | 8.797 | 0.9 | 1.508551 | element 14, silica |
| 28 | 4.506 | 0.52 | air |  |
| 29 | 5.351 | 2.58 | 1.468033 | element 15, calcium fluorite |
| 30 | -69.28 | 0.1 | air |  |
| 31 | 6.678 | 1.74 | 1.468033 | element 16, calcium fluorite |
| 32 | 17.761 | 0.1 | air |  |
| 33 | 4.11 | 1.83 | 1.468033 | element 17, calcium fluorite |
| 34 | 9.169 | 0.1 | air |  |
| 35 | 1.817 | 1.87 | 1.508551 | element 18, silica |
| 36 | 4.546 | 0.27 | air | to the specimen |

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
