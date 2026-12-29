# Tube lens, 3 elements, 300 mm

- lens: US5144475A/table-2
- source: US5144475A
- example: Table 2
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- wavelength_um: 0.29806
- reading: AI

## Description

A tube lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Objective lens system for use within
microscope". It has 3 elements with spherical surfaces only. The focal length is 300 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 298.06 nm.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 5.
- Field: image heights up to 5.4.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23 | 7 | 1.454404 | element 1, fluorite |
| 2 | -31.54 | 2.75 | air |  |
| 3 | -23.18 | 7 | 1.488346 | element 2, quartz |
| 4 | 33.71 | 86.4 | air |  |
| 5 | -10.53 | 7 | 1.488346 | element 3, quartz |
| 6 | -13.488 | 109.4718 | air | to the paraxial focus |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Aperture: it follows from the objectives of the patent: focal length 15, numerical aperture 1/6.
- Field: the patent prints an image size of 10.8.
