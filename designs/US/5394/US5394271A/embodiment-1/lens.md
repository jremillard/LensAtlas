# Microscope tube lens, 3 elements, 100 mm

- lens: US5394271A/embodiment-1
- source: US5394271A
- example: Embodiment 1
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 15.39
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by Olympus Optical Co., Ltd. from the patent "Optical system for
microscopes". It has 3 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 6.11.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5194 | 1.6667 | 1.48749 / 70.2 | element 1 |
| 2 | 154.9333 | 0.1866 | air |  |
| 3 | 18.2894 | 3.3333 | 1.72342 / 37.95 | element 2 |
| 4 | -50.5194 | 1.4444 | 1.7185 / 33.52 | element 3 |
| 5 | 14.404 | 83.63328 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
