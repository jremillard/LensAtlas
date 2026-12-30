# Projection lens, 6 elements, 100 mm, f/7

- lens: US4913540A/example-6
- source: US4913540A
- example: Example 6 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 7
- half_field_deg: 26
- magnification: 0.057
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telecentric projection
lens system". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/7,
with a half field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1758.824 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.729 | 2.5 | 1.762 / 40.1 | element 1 |
| 2 | 640.412 | 13.2 | air |  |
| 3 | 115.308 | 2.5 | 1.726 / 53.5 | element 2 |
| 4 | 40.233 | 17.99 | air |  |
| 5 | -27.975 | 3.13 | 1.80518 / 25.4 | element 3 |
| 6 | 289.136 | 22.28 | 1.65844 / 50.9 | element 4 |
| 7 | -43.492 | 2.58 | air |  |
| 8 | -164.757 | 13.05 | 1.63854 / 55.4 | element 5 |
| 9 | -76.918 | 0.63 | air |  |
| 10 | 242.966 | 23.71 | 1.63854 / 55.4 | element 6 |
| 11 | -124.119 | 97.27048 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 6 in text.md |
| fI_fII | focal length of element 1 divided by that of element 2 |  | -0.872 |  | 0.003 | printed | Example 6 in text.md |
| fIII | focal length of surfaces 5 to 11 |  | 85 | mm | 0.3 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of surface 10 is printed as 1.68354 and taken as 1.63854, the glass
  of surface 8, which has the same Abbe number 55.4. Then the focal length is 99.98 mm (as printed:
  95.1) and the printed group values follow.
- The patent prints the magnification -0.057 but no object distance. The object distance and the
  last thickness are calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
