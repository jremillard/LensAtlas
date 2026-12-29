# Microscope objective, 18 elements, 1.8 mm, NA 0.9

- lens: US6822805B2/data-4
- source: US6822805B2
- example: Data 4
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.2196.
- Field: image heights up to 0.0275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.22 | 4.2 | 1.508551 | element 1, silica |
| 2 | 2.26 | 0.7 | air |  |
| 3 | -2.05 | 4.2 | 1.468033 | element 2, calcium fluorite |
| 4 | 7.14 | 6.04 | air |  |
| 5 | -48.6 | 2.41 | 1.468033 | element 3, calcium fluorite |
| 6 | -4.35 | 0.74 | air |  |
| 7 | -3.44 | 1 | 1.508551 | element 4, silica |
| 8 | 17.97 | 0.2 | air |  |
| 9 | 19.16 | 2.75 | 1.468033 | element 5, calcium fluorite |
| 10 | -9.07 | 0.1 | air |  |
| 11 | 9.24 | 6.39 | 1.468033 | element 6, calcium fluorite |
| 12 | -8.33 | 0.47 | air |  |
| 13 | -7.06 | 2.16 | 1.508551 | element 7, silica |
| 14 | 10.48 | 0.21 | air |  |
| 15 | 10.85 | 5.13 | 1.468033 | element 8, calcium fluorite |
| 16 | -8.18 | 0.22 | air |  |
| 17 | -7.95 | 1.07 | 1.508551 | element 9, silica |
| 18 | 16.07 | 0.05 | air |  |
| 19 | 13.98 | 4.68 | 1.468033 | element 10, calcium fluorite |
| 20 | -10.32 | 0.1 | air |  |
| 21 | 44.97 | 1 | 1.508551 | element 11, silica |
| 22 | 6.94 | 0.22 | air |  |
| 23 | 7.07 | 4.49 | 1.468033 | element 12, calcium fluorite |
| 24 | -11.02 | 0.21 | air |  |
| 25 | -10.43 | 0.96 | 1.508551 | element 13, silica |
| 26 | -90.51 | 0.1 | air |  |
| 27 | 11.3 | 0.9 | 1.508551 | element 14, silica |
| 28 | 4.54 | 0.58 | air |  |
| 29 | 5.46 | 2.61 | 1.468033 | element 15, calcium fluorite |
| 30 | -210.58 | 0.1 | air |  |
| 31 | 6.43 | 1.82 | 1.468033 | element 16, calcium fluorite |
| 32 | 16.52 | 0.1 | air |  |
| 33 | 3.96 | 1.87 | 1.468033 | element 17, calcium fluorite |
| 34 | 7.91 | 0.1 | air |  |
| 35 | 1.95 | 1.87 | 1.508551 | element 18, silica |
| 36 | 5.67 | 0.26 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.26 after the last surface: the paraxial focus is at 0.2674. The specimen of the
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
