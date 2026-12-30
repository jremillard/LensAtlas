# Projection lens, 9 elements, 28.1 mm, f/3.3

- lens: US6188522B1/example-9
- source: US6188522B1
- example: Example 9 (Table 9) in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.1
- f_number: 3.3
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projector using the same". It has 9 elements with spherical surfaces only. The focal length is 28.1
mm at f/3.3, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.015 | 1.7 | 1.51454 / 54.7 | element 1 |
| 2 | 11.087 | 4 | air |  |
| 3 | 57.851 | 4 | 1.7725 / 49.62 | element 2 |
| 4 | -79.932 | 1.2 | air |  |
| 5 | -37.82 | 2 | 1.497 / 81.5 | element 3 |
| 6 | 12.676 | 5.6 | 1.50137 / 56.46 | element 4 |
| 7 | -55.012 | 1.3 | air |  |
| 8 | 204.097 | 4 | 1.7495 / 35 | element 5 |
| 9 | -68.864 | 1.5 | 1.76182 / 26.61 | element 6 |
| 10 | 82.4 | 1 | air |  |
| 11 | -143.783 | 3 | 1.7945 / 45.39 | element 7 |
| 12 | -15.036 | 1 | air |  |
| 13 | -11.978 | 1.5 | 1.69895 / 30.05 | element 8 |
| 14 | 48.703 | 0.4 | air |  |
| 15 | 103.806 | 2.8 | 1.7945 / 45.39 | element 9 |
| 16 | -15.511 | 33.6381 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.1 | mm | 0.112 | printed | Example 9 (Table 9) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the lens has its aperture stop at the back, with few lenses behind it, and
  prints no place. Rays over the whole field are sharpest with the stop near surface 11.
- The patent prints 34.8 for the distance to the image, for a screen at a finite distance. The table
  gives 33.64 for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
