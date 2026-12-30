# Reading lens, 5 elements, 100 mm, f/4.5

- lens: US4781449A/example-5
- source: US4781449A
- example: Example 5 in text.md
- type: reading lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.5
- magnification: -0.112
- wavelength_um: 0.5876
- reading: AI

## Description

A reading lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle reading lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 938.32 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.917 | 8.09 | 1.49186 / 57.4 | element 1 |
| 2 | 29.1 | 15.5 | air |  |
| 3 | 62.324 | 12.09 | 1.83481 / 42.7 | element 2 |
| 4 | -199.026 | 7.19 | air |  |
| 5 | -71.52 | 8.09 | 1.80518 / 25.4 | element 3 |
| 6 | 89.391 | 2.06 | air |  |
| 7 | -228.9 | 15.74 | 1.804 / 46.6 | element 4 |
| 8 | -40.249 | 110.09 | air |  |
| 9 | infinity | 6.29 | 1.51633 / 64.1 | element 5 |
| 10 | infinity | 0.06098229 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 5 in text.md |
| m | magnification | paraxial | -0.112 |  | 0.0005 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a half view angle of about 28 to 30 degrees for the lenses of the patent, not one
  for each example.
- The object distance is not printed; it follows from the printed magnification -0.112. The image
  then falls on the rear side of the cover glass of the sensor to 0.06 mm.
- The index of the cover glass is not printed. 1.51633/64.1, the glass of the first element, is
  taken; the image position confirms it.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
