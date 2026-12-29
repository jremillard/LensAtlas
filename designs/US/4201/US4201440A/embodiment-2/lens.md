# Micro film lens for 365 nm, 1/10, NA 0.30, embodiment 2

- lens: US4201440A/embodiment-2
- source: US4201440A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- magnification: -0.1
- numerical_aperture: 0.3
- wavelength_um: 0.365
- reading: AI

## Description

A lens that makes a picture of a drawing or a page on micro film, ten times smaller, with
ultraviolet light of 365 nm, by Olympus. It has 12 lens elements and is close to a lens for making
computer chips. The patent gives the dimensions for a focal length of 1; they are taken as mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 365 nm.

## System

- Object at a distance of 8.805551 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.03.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.7856 | 0.2148 | 1.64089 | Abbe number at the d line 42.32 |
| 2 | 1.2886 | 0.3436 | 1.64083 | Abbe number at the d line 56.36 |
| 3 | -38.9024 | 1.3916 | air |  |
| 4 | 41.5498 | 0.2792 | 1.64083 | Abbe number at the d line 56.36 |
| 5 | -3.4487 | 0.0086 | air |  |
| 6 | 2.515 | 0.3651 | 1.64083 | Abbe number at the d line 56.36 |
| 7 | -11.3553 | 0.0041 | air |  |
| 8 | 1.4984 | 0.2645 | 1.64083 | Abbe number at the d line 56.36 |
| 9 | 2.745 | 0.0041 | air |  |
| 10 | 1.0711 | 0.235 | 1.64083 | Abbe number at the d line 56.36 |
| 11 | 1.3387 | 0.0041 | air |  |
| 12 | 0.8123 | 0.3942 | 1.58016 | Abbe number at the d line 58.62 |
| 13 | -3.4653 | 0.0828 | 1.67357 | Abbe number at the d line 35.70 |
| 14 | 0.3485 | 0.2898 | air |  |
| 15 | -1.1694 | 0.1469 | 1.67357 | Abbe number at the d line 35.70 |
| 16 | -2.0685 | 0.0335 | air |  |
| 17 | -1.9939 | 0.0726 | 1.54930 | Abbe number at the d line 50.84 |
| 18 | 0.456 | 0.1597 | 1.66596 | Abbe number at the d line 60.25 |
| 19 | -0.8228 | 0.0282 | air |  |
| 20 | 0.4608 | 0.2804 | 1.50405 | Abbe number at the d line 70.15 |
| 21 | 0.6119 | 0.01768292 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and last thickness: calculated for the magnification 1/10. The patent does not
  print them.
- The refractive indices are at 365 nm, the Abbe numbers of the remarks at the d line, as the patent
  says.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent prints NA 0.30 and the reduction 1/10. The value at the object is 0.30
  divided by 10.
