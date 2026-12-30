# Converter lens, 5 elements, -130.91 mm

- lens: US4478497A/embodiment-2
- source: US4478497A
- example: Embodiment 2 in text.md
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -130.91
- wavelength_um: 0.5876
- reading: AI

## Description

A converter by Olympus that is put between a long telephoto lens and the camera and makes the focal
length 1.4 times as long. It has five elements. The focal length is -130.91 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.6302 | 1.5 | 1.81554 / 44.45 | element 1 |
| 2 | 28.5786 | 7.388 | 1.5927 / 35.29 | element 2 |
| 3 | -90.9828 | 1.8 | air |  |
| 4 | -150.7204 | 1.5 | 1.7725 / 49.66 | element 3 |
| 5 | 72.2381 | 5 | air |  |
| 6 | 39.0715 | 6.308 | 1.51633 / 64.15 | element 4 |
| 7 | -89.6511 | 0.5 | air |  |
| 8 | -93.7935 | 2 | 1.7725 / 49.66 | element 5 |
| 9 | 107.6032 | -136.5479 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -130.91 | mm | 0.05 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula with the focal length is an image in the patent. The focal length here follows from
  the printed value of condition 5, (n1 - n2) |f| / r2 = 1.0208, and agrees with the table.
- The patent does not print the distance between the camera lens and the converter. The camera lens
  used with it is the lens "master-lens" of this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
