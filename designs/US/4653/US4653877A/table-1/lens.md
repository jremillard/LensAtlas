# Telephoto lens for a rear focusing converter, 11 elements, 300 mm, f/2

- lens: US4653877A/table-1
- source: US4653877A
- example: TABLE 1 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Nippon Kogaku K. K. from the patent "Rear-focus conversion device lens for
telephoto lens". It has 11 elements with spherical surfaces only. The focal length is 300 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 443.373 | 14.5 | 1.49782 / 82.3 | element 1 |
| 2 | -745.663 | 0.5 | air |  |
| 3 | 235.41 | 21 | 1.49782 / 82.3 | element 2 |
| 4 | -599.816 | 6.85 | air |  |
| 5 | -527.848 | 6 | 1.7495 / 35.2 | element 3 |
| 6 | 473.787 | 1.7 | air |  |
| 7 | 176.9 | 15 | 1.49782 / 82.3 | element 4 |
| 8 | 558.189 | 102.701 | air |  |
| 9 | 749.672 | 8 | 1.79504 / 28.6 | element 5 |
| 10 | -189.496 | 3.65 | 1.51454 / 54.6 | element 6 |
| 11 | 125.271 | 12 | air |  |
| 12 | -148.765 | 4.8 | 1.4645 / 65.8 | element 7 |
| 13 | 97.985 | 28.388 | air |  |
| 14 | -1754.216 | 1.5 | 1.68893 / 31.1 | element 8 |
| 15 | 110 | 7.75 | 1.6935 / 53.8 | element 9 |
| 16 | -317.94 | 2 | air |  |
| 17 | 169.454 | 2.4 | 1.69895 / 30.1 | element 10 |
| 18 | 113.525 | 8 | 1.6968 / 55.6 | element 11 |
| 19 | -254.06 | 112.223 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | TABLE 1 in text.md |
| bf | paraxial focus from the last surface |  | 112.223 | mm | 1.8 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses this lens as the objective in front of all its converters. A filter of 2 mm
  (1.5168 / 64.1) stands 31.504 mm behind the last surface. The printed image distance of 112.223 mm
  is without it, so it is left out here.
- The table was read by an AI from the text of the patent and traced before it was taken.
