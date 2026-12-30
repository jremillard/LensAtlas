# Projection lens for overhead projectors, 3 elements, 342 mm, f/6.2

- lens: US5596455A/example-4
- source: US5596455A
- example: Example 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 342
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

- Object at a distance of 2251.6 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 176.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.366 | 14.09 | 1.523/58.5 |  |
| 2 | -103.288 | 5.68 | air |  |
| 3 | -60.592 | 3 | 1.523/51.5 |  |
| 4 | 124.507 | 10.37 | air |  |
| 5 | -81.626 | 8.28 | 1.523/58.5 |  |
| 6 | -49.906 | 380 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 342 | mm | 1.37 | printed | Example 4, in text.md |
| image | paraxial image behind the last surface |  | 380 | mm | 0.5 | printed | Example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the screen is not printed. 2251.6 mm is calculated: it puts the picture of the
  screen at the printed 380 mm behind the lens. The text names -0.19 as the usual magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
