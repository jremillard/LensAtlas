# Relay lens, 4 elements, 62.5 mm

- lens: US4449794A/embodiment-1
- source: US4449794A
- example: Embodiment 1 in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 62.5
- magnification: -1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Nippon Kogaku K.K. from the patent "Imaging optical system". It has 4 elements with
spherical surfaces only. The focal length is 62.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 16.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: object heights up to 11.35.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.5 | 5 | 1.713 / 54 | element 1 |
| 2 | -68.64 | 35.7 | air |  |
| 3 | 11.96 | 3 | 1.62041 / 60.4 | element 2 |
| 4 | 37.965 | 3 | air |  |
| 5 | -15.952 | 1.5 | 1.64831 / 33.8 | element 3 |
| 6 | 10.98 | 5 | air |  |
| 7 | 67.3 | 4 | 1.62041 / 60.4 | element 4 |
| 8 | -12.3 | 100.2632 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 62.5 | mm | 0.25 | printed | Embodiment 1 in text.md |
| magnification | magnification |  | -1.9 |  | 0.03 | printed | Embodiment 1 in text.md |
| front_lens | focal length of element 1 |  | 42 | mm | 0.2 | printed | Embodiment 1 in text.md |
| rear_group | focal length of elements 2 to 4 |  | 45.8 | mm | 0.3 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the field number 22.7, the diameter of the picture that is relayed. At 1.90
  times it gives 43.1 mm, the diagonal of 35 mm film.
- The object is the picture that the telescope objective makes in the air, at the printed distance
  d0 in front of surface 1. The lens is moved to change from looking to photography; the
  magnification 1.90 is that for photography.
- The table was read by an AI from the text of the patent and traced before it was taken.
