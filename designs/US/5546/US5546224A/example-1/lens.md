# Eyepiece of a video camera finder that watches the eye, 30 mm

- lens: US5546224A/example-1
- source: US5546224A
- example: Numerical Value Example 1 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Viewfinder device wherein the spacing between
the display and the optical system is variable to effect diopter adjustment". It has 2 elements with
spherical surfaces only. The focal length is 30 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.829 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.62 | 1.51633 / 64.2 | plate |
| 2 | infinity | 10.43 | air |  |
| 3 | 150 | 4.6 | 1.50137 / 56.4 | element 1 |
| 4 | -25.028 | 18.36 | air |  |
| 5 | infinity | 3.8 | 1.58313 / 59.4 | element 2 |
| 6 | -29.193 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | Numerical Value Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the last lens is printed as 1.83130. Used here: 1.58313, the glass with Abbe number
  59.4. Then the focal length is 30.00 mm as printed; as printed it would be 26.4 mm.
- The object is the small display; its distance is not printed. The one used here, 1.829 mm in front
  of the first glass (its cover), makes the light reach the eye parallel. Moving the display adjusts
  the finder to the eye.
- A dichroic mirror in the large space sends infrared light from the eye to a sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
