# Converter lens, 5 elements, -125.71 mm

- lens: US4478497A/embodiment-1
- source: US4478497A
- example: Embodiment 1 in text.md
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -125.71
- wavelength_um: 0.5876
- reading: AI

## Description

A converter by Olympus that is put between a long telephoto lens and the camera and makes the focal
length 1.4 times as long. It has five elements. The focal length is -125.71 mm.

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
| 1 | 460.8326 | 1.5 | 1.83481 / 42.72 | element 1 |
| 2 | 32.6166 | 7.1 | 1.5927 / 35.29 | element 2 |
| 3 | -73.6978 | 6.5 | air |  |
| 4 | -71.885 | 1.5 | 1.788 / 47.43 | element 3 |
| 5 | 155.6632 | 0.2 | air |  |
| 6 | 50.1473 | 6.5 | 1.51742 / 52.41 | element 4 |
| 7 | -67.0862 | 1 | air |  |
| 8 | -92.9962 | 2 | 1.81554 / 44.5 | element 5 |
| 9 | 217.1568 | -129.3224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -125.71 | mm | 0.05 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula with the focal length is an image in the patent. The focal length here follows from
  the printed value of condition 5, (n1 - n2) |f| / r2 = 0.9331, and agrees with the table.
- The patent does not print the distance between the camera lens and the converter. The camera lens
  used with it is the lens "master-lens" of this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
