# Microscope objective, 18 elements, 1.8 mm, NA 0.9

- lens: US6822805B2/data-6
- source: US6822805B2
- example: Data 6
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.24.
- Field: image heights up to 0.0275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.956 | 3.35 | 1.508551 | element 1, silica |
| 2 | 2.56 | 0.71 | air |  |
| 3 | -2.266 | 3.13 | 1.468033 | element 2, calcium fluorite |
| 4 | 7.9 | 14.18 | air |  |
| 5 | 96.867 | 3.56 | 1.468033 | element 3, calcium fluorite |
| 6 | -7.356 | 0.93 | air |  |
| 7 | -5.278 | 1.26 | 1.508551 | element 4, silica |
| 8 | 11.645 | 0.48 | air |  |
| 9 | 14.597 | 3.75 | 1.468033 | element 5, calcium fluorite |
| 10 | -13.845 | 0.11 | air |  |
| 11 | 13.179 | 5.16 | 1.468033 | element 6, calcium fluorite |
| 12 | -11.92 | 0.95 | air |  |
| 13 | -9.147 | 1.22 | 1.508551 | element 7, silica |
| 14 | 17.384 | 0.33 | air |  |
| 15 | 18.543 | 6.09 | 1.468033 | element 8, calcium fluorite |
| 16 | -11.843 | 0.1 | air |  |
| 17 | -20.276 | 1 | 1.508551 | element 9, silica |
| 18 | 14.645 | 0.3 | air |  |
| 19 | 15.06 | 5.71 | 1.468033 | element 10, calcium fluorite |
| 20 | -14.276 | 0.1 | air |  |
| 21 | -296.265 | 1 | 1.508551 | element 11, silica |
| 22 | 9.078 | 0.22 | air |  |
| 23 | 9.221 | 5.72 | 1.468033 | element 12, calcium fluorite |
| 24 | -13.321 | 0.3 | air |  |
| 25 | -12.604 | 0.96 | 1.508551 | element 13, silica |
| 26 | -75.401 | 0.11 | air |  |
| 27 | 12.569 | 1.21 | 1.508551 | element 14, silica |
| 28 | 5.957 | 0.84 | air |  |
| 29 | 7.437 | 3.15 | 1.468033 | element 15, calcium fluorite |
| 30 | -67.082 | 0.11 | air |  |
| 31 | 8.44 | 2.19 | 1.468033 | element 16, calcium fluorite |
| 32 | 18.153 | 0.12 | air |  |
| 33 | 4.761 | 2.28 | 1.468033 | element 17, calcium fluorite |
| 34 | 7.583 | 0.1 | air |  |
| 35 | 2.617 | 2.21 | 1.508551 | element 18, silica |
| 36 | 8.399 | 0.49 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.49 after the last surface: the paraxial focus is at 0.497. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints a field number of 5.5 and a magnification of 100.
