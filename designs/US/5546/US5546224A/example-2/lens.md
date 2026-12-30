# Eyepiece of a video camera finder that watches the eye, 21 mm

- lens: US5546224A/example-2
- source: US5546224A
- example: Numerical Value Example 2 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Viewfinder device wherein the spacing between
the display and the optical system is variable to effect diopter adjustment". It has 4 elements with
spherical surfaces only. The focal length is 21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.896 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.62 | 1.51633 / 64.2 | plate |
| 2 | infinity | 7.24 | air |  |
| 3 | infinity | 3.2 | 1.49171 / 57.4 | element 1 |
| 4 | -23.633 | 0.2 | air |  |
| 5 | 187.5 | 3.3 | 1.49171 / 57.4 | element 2 |
| 6 | -25.029 | 12.12 | air |  |
| 7 | infinity | 1.3 | 1.84666 / 23.8 | element 3 |
| 8 | 47.15 | 3.9 | 1.62299 / 58.2 | element 4 |
| 9 | -25.44 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.084 | printed | Numerical Value Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 9 is printed as 25.44. Used here: -25.44. Then the focal length is 21.00 mm
  as printed; as printed it would be 30.8 mm.
- The object is the small display; its distance is not printed. The one used here, 0.896 mm in front
  of the first glass (its cover), makes the light reach the eye parallel. Moving the display adjusts
  the finder to the eye.
- A dichroic mirror in the large space sends infrared light from the eye to a sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
