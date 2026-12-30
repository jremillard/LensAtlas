# Copier lens, 8 elements, 100.003 mm, f/4.5

- lens: US4836664A/example-2
- source: US4836664A
- example: Example 2 in text.md
- type: copier lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.003
- f_number: 4.5
- half_field_deg: 19.3
- wavelength_um: 0.5876
- reading: AI

## Description

A copier lens by Ricoh Company, Ltd. from the patent "Lens system for a copier". It has 8 elements
with spherical surfaces only. The focal length is 100.003 mm at f/4.5, with a half field of 19.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.89 | 6.963 | 1.7725 / 49.6 | element 1 |
| 2 | -156.615 | 0.047 | air |  |
| 3 | -147.066 | 4.57 | 1.6134 / 44.3 | element 2 |
| 4 | 20.376 | 1.233 | air |  |
| 5 | 23.215 | 1.398 | 1.589 / 48.5 | element 3 |
| 6 | 18.833 | 2.953 | 1.48749 / 70.4 | element 4 |
| 7 | 40.777 | 0.985 | air |  |
| 8 | infinity | 0.985 | air | stop |
| 9 | -40.777 | 2.953 | 1.48749 / 70.4 | element 5 |
| 10 | -18.833 | 1.398 | 1.589 / 48.5 | element 6 |
| 11 | -23.215 | 1.233 | air |  |
| 12 | -20.376 | 4.57 | 1.6134 / 44.3 | element 7 |
| 13 | 156.615 | 6.963 | 1.7725 / 49.6 | element 8 |
| 14 | -32.89 | 82.68185 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.003 | mm | 0.4 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is symmetric to the stop and made for copying at 1:1 (image height 70 mm). The printed
  focal length 100.003 mm is 1.7 percent longer than the calculated 98.36 mm. The printed focal
  lengths of the two half groups follow from the table to all digits (elements 1 and 2: -961.056 mm,
  elements 3 and 4: 112.476 mm), so the radii are right; perhaps a space differs.
- The image distance is not printed; the last thickness is for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
