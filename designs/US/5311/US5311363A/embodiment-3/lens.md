# Enlarger lens, 7 elements, 58.59 mm, f/6.5

- lens: US5311363A/embodiment-3
- source: US5311363A
- example: Third embodiment in text.md
- type: enlarger lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 58.59
- f_number: 6.5
- half_field_deg: 6.65
- magnification: -1/7.78
- wavelength_um: 0.5876
- reading: AI

## Description

A enlarger lens by Fuji Photo Optical Co., Ltd. from the patent "Fixed-focal-length lens system". It
has 7 elements with spherical surfaces only. The focal length is 58.59 mm at f/6.5, with a half
field of 6.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 450.23 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.654 | 1.85 | 1.73447 / 54.4 | element 1 |
| 2 | 25.776 | 6.65 | air |  |
| 3 | -55.91 | 3.78 | 1.77331 / 51.8 | element 2 |
| 4 | 48.812 | 1 | air |  |
| 5 | 52.056 | 11.75 | 1.5482 / 42.8 | element 3 |
| 6 | -56.919 | 21.72 | air |  |
| 7 | 131.23 | 10.59 | 1.61374 / 51.7 | element 4 |
| 8 | -84.526 | 42.02 | air |  |
| 9 | -66.228 | 1.4 | 1.78566 / 40.4 | element 5 |
| 10 | 70.87 | 3.5 | 1.497 / 81.6 | element 6 |
| 11 | -46.321 | 0.5 | air |  |
| 12 | 133.13 | 3 | 1.48749 / 70.2 | element 7 |
| 13 | -60.082 | 141.9825 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.59 | mm | 0.234 | printed | Third embodiment in text.md |
| back_infinity | image distance for an object at infinity |  | 134.46 | mm | 0.05 | printed | the table in front of the lens table, "effective back focus Bf" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification but not the object distance. It is calculated here from the
  table; print and negative are then 700 mm apart in all three embodiments.
- The surfaces are numbered from the side of the print.
- The table was read by an AI from the text of the patent and traced before it was taken.
