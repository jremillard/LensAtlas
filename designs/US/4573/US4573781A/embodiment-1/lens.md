# Viewfinder with two image planes, 15 elements

- lens: US4573781A/embodiment-1
- source: US4573781A
- example: numerical example in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon for a still camera. The picture of the camera lens lies inside the front glass
block. A relay lens makes a second picture near a focusing screen (surfaces 17 and 18), and the
eyepiece (surfaces 19 to 27) shows it to the eye. The light is reflected four times in the glass
blocks; they are drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -13.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 43.48 | 1.51633 / 64.1 |  |
| 2 | infinity | 1.45 | air |  |
| 3 | 769.013 | 1 | 1.834 / 37.2 | element 1 |
| 4 | 12.444 | 4 | 1.54739 / 53.6 | element 2 |
| 5 | -27.782 | 0.15 | air |  |
| 6 | 37.282 | 1.7 | 1.51633 / 64.1 | element 3 |
| 7 | -123.684 | 1.5 | air |  |
| 8 | infinity | 23 | 1.51633 / 64.1 |  |
| 9 | infinity | 1.5 | air |  |
| 10 | 418.588 | 2.2 | 1.60311 / 60.7 | element 4 |
| 11 | -23.049 | 0.15 | air |  |
| 12 | 14.155 | 1 | 1.80518 / 25.4 | element 5 |
| 13 | 8.482 | 4.2 | 1.60311 / 60.7 | element 6 |
| 14 | 65.792 | 22.53 | air |  |
| 15 | -9.12 | 1 | 1.7725 / 49.6 | element 7 |
| 16 | infinity | 0.65 | air |  |
| 17 | infinity | 1.53 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.6 | air |  |
| 19 | infinity | 4.5 | 1.804 / 46.6 | element 8 |
| 20 | -9.999 | 20 | air |  |
| 21 | -13.541 | 2.5 | 1.60311 / 60.7 | element 9 |
| 22 | -12.77 | 0.15 | air |  |
| 23 | -83.756 | 3.3 | 1.60311 / 60.7 | element 10 |
| 24 | -33.338 | 0.15 | air |  |
| 25 | 21.625 | 4.6 | 1.60311 / 60.7 | element 11 |
| 26 | -17.208 | 1 | 1.71736 / 29.5 | element 12 |
| 27 | 74.842 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of surfaces 19 to 27 |  | 19.97 | mm | 0.002 | printed | numerical example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first image plane is printed as 20.47 mm behind surface 1, inside the glass block. In air that
  is 20.47 / 1.51633 = 13.5 mm.
- With this object the light leaves the eyepiece nearly parallel (it seems to come from 1.8 m away).
  The second image falls 1.6 mm in front of the screen surface 17, although the text says it lies on
  the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
