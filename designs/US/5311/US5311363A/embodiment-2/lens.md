# Enlarger lens, 7 elements, 60.87 mm, f/6.5

- lens: US5311363A/embodiment-2
- source: US5311363A
- example: Second embodiment in text.md
- type: enlarger lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.87
- f_number: 6.5
- half_field_deg: 7.85
- magnification: -1/7.78
- wavelength_um: 0.5876
- reading: AI

## Description

A enlarger lens by Fuji Photo Optical Co., Ltd. from the patent "Fixed-focal-length lens system". It
has 7 elements with spherical surfaces only. The focal length is 60.87 mm at f/6.5, with a half
field of 7.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 465.46 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.121 | 6.736 | 1.73341 / 54.4 | element 1 |
| 2 | 26.064 | 6.2 | air |  |
| 3 | -34.287 | 3.11 | 1.7725 / 49.5 | element 2 |
| 4 | 52.999 | 13.56 | 1.54895 / 44.8 | element 3 |
| 5 | -37.44 | 21.05 | air |  |
| 6 | 77.306 | 15.5 | 1.51931 / 68.7 | element 4 |
| 7 | -86.491 | 40.5 | air |  |
| 8 | -180.01 | 1.2 | 1.78426 / 30.3 | element 5 |
| 9 | 97.87 | 1.4 | air |  |
| 10 | 555.69 | 3.5 | 1.497 / 81.6 | element 6 |
| 11 | -54.202 | 0.5 | air |  |
| 12 | 75.911 | 3.79 | 1.48749 / 70.2 | element 7 |
| 13 | -235.95 | 117.4881 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.87 | mm | 0.243 | printed | Second embodiment in text.md |
| back_infinity | image distance for an object at infinity |  | 109.66 | mm | 0.05 | printed | the table in front of the lens table, "effective back focus Bf" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification but not the object distance. It is calculated here from the
  table; print and negative are then 700 mm apart in all three embodiments.
- The surfaces are numbered from the side of the print.
- The table was read by an AI from the text of the patent and traced before it was taken.
