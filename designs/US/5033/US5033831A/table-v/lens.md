# Telescope lens with a liquid between two glasses, 60 inch, three colors

- lens: US5033831A/table-v
- source: US5033831A
- example: Table V, in text.md
- type: telescope objective
- elements: 3
- surfaces: sphere
- materials: model glass and liquid
- configurations: 1
- object: infinity
- focal_length_mm: 1524.0
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for telescopes by Lockheed with a thin layer of liquid between two glass lenses. The liquid
splits colors much more than glass, so cheap glasses are enough to bring three colors to the same
focus. Here the liquid has the most power and the three colors meet.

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
| 1 | 400.05 | 16.51 | 1.5168 / 64.15 | BK7 |
| 2 | -566.7248 | 2.3876 | 1.5500 / 20.60 | Cargille liquid 550206 |
| 3 | -405.1808 | 8.89 | 1.6200 / 36.37 | F2 |
| 4 | 1486.9414 | 1490.6752 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1524 | mm | 6.1 | printed | text |
| image | image distance from the last surface | light from infinity | 1490.6752 | mm | 5.963 | printed | Table v |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- Focal length: the text gives an aperture of 6 inches at F/10, so 60 inches.
- Surface 1: the radius is printed as 17.750 inches, in the claim too. It is 15.750 here: with it
  the focal length is 59.997 inches and the image distance 58.689 (printed 58.688). With 17.750 they
  are 77.3 and 75.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
