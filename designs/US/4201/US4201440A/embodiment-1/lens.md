# Micro film lens for 365 nm, 1/10, NA 0.30, embodiment 1

- lens: US4201440A/embodiment-1
- source: US4201440A
- example: Embodiment 1, in text.md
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

- Object at a distance of 8.677273 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.03.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.6918 | 0.3359 | 1.50405 | Abbe number at the d line 70.15 |
| 2 | -2.5058 | 0.1679 | 1.67357 | Abbe number at the d line 35.70 |
| 3 | 7.4793 | 1.3684 | air |  |
| 4 | 34.4297 | 0.2749 | 1.64083 | Abbe number at the d line 56.36 |
| 5 | -2.9883 | 0.0084 | air |  |
| 6 | 2.5689 | 0.3594 | 1.64083 | Abbe number at the d line 56.36 |
| 7 | -13.5736 | 0.0041 | air |  |
| 8 | 1.2594 | 0.2603 | 1.64083 | Abbe number at the d line 56.36 |
| 9 | 2.4748 | 0.0041 | air |  |
| 10 | 0.9243 | 0.2314 | 1.64083 | Abbe number at the d line 56.36 |
| 11 | 1.1089 | 0.0041 | air |  |
| 12 | 0.7576 | 0.2939 | 1.58016 | Abbe number at the d line 58.62 |
| 13 | 4.9475 | 0.1259 | 1.67357 | Abbe number at the d line 35.70 |
| 14 | 0.3169 | 0.3421 | air |  |
| 15 | -0.8299 | 0.1446 | 1.67357 | Abbe number at the d line 35.70 |
| 16 | -2.0211 | 0.033 | air |  |
| 17 | -2.4178 | 0.0715 | 1.54930 | Abbe number at the d line 50.84 |
| 18 | 0.43 | 0.1572 | 1.66596 | Abbe number at the d line 60.25 |
| 19 | -0.8009 | 0.0278 | air |  |
| 20 | 0.4379 | 0.2079 | 1.50405 | Abbe number at the d line 70.15 |
| 21 | 0.8048 | 0.06503975 | air |  |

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
