# Projection lens for overhead projectors, 3 elements, 342 mm, f/6.2

- lens: US5596455A/example-2
- source: US5596455A
- example: Example 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 356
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

- Object at a distance of 2418.8 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 176.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.222 | 13.86 | 1.523/58.5 |  |
| 2 | -101.222 | 5.29 | air |  |
| 3 | -60.82 | 3 | 1.532/48.8 |  |
| 4 | 139.165 | 9.97 | air |  |
| 5 | -81.173 | 8.33 | 1.523/58.5 |  |
| 6 | -49.636 | 380 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 356 | mm | 15 | printed | Example 2, in text.md |
| image | paraxial image behind the last surface |  | 380 | mm | 0.5 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the screen is not printed. 2418.8 mm is calculated: it puts the picture of the
  screen at the printed 380 mm behind the lens. The text names -0.19 as the usual magnification.
- The text says 356 mm for the focal length. The table gives 342.5 mm, like the sister examples 3
  and 4 (342 mm), and only that fits the distance of 380 mm. So 356 looks like a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
