# Projection lens for overhead projectors, 3 elements, 345 mm, f/6.2

- lens: US5596455A/example-1
- source: US5596455A
- example: Example 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 345
- f_number: 6.2
- wavelength_um: 0.5876
- reading: AI

## Description

A three-element projection lens for overhead projectors by 3M. It uses only cheap glass and still
gives a sharp picture. The table runs from the screen to the sheet.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2395.6 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 176.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.523 | 13.74 | 1.523/58.5 |  |
| 2 | -112.996 | 6 | air |  |
| 3 | -64.327 | 3 | 1.532/48.8 |  |
| 4 | 125.431 | 10.07 | air |  |
| 5 | -85.064 | 8.2 | 1.523/58.5 |  |
| 6 | -51.164 | 380 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 345 | mm | 1.38 | printed | Example 1, in text.md |
| image | paraxial image behind the last surface |  | 380 | mm | 0.5 | printed | Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the screen is not printed. 2395.6 mm is calculated: it puts the picture of the
  screen at the printed 380 mm behind the lens. The text names -0.19 as the usual magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
