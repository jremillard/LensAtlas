# Projection lens, 5 elements, 198.04 mm, f/8.5

- lens: US4753523A/embodiment-1
- source: US4753523A
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 198.04
- f_number: 8.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Nippon Kogaku K. K. from the patent "Low magnification projection objective
lens". It has 5 elements with spherical surfaces only. The focal length is 198.04 mm at f/8.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 999.876 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.267 | 20.5 | 1.6935 / 53.8 | element 1 |
| 2 | -75.766 | 7.35 | 1.7495 / 35.2 | element 2 |
| 3 | 101.875 | 28.8 | air |  |
| 4 | -21.723 | 3.9 | 1.7495 / 35.2 | element 3 |
| 5 | 69.467 | 12.55 | 1.58267 / 46.5 | element 4 |
| 6 | -37.155 | 66.05 | air |  |
| 7 | 202.527 | 10 | 1.80454 / 39.6 | element 5 |
| 8 | -175.216 | 57.67 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 198.04 | mm | 0.792 | printed | Embodiment 1 in text.md |
| f1 | focal length of surfaces 1 to 3 |  | 84.58 | mm | 0.05 | printed | Table 1 in text.md |
| f2 | focal length of surfaces 4 to 6 |  | -64.15 | mm | 0.05 | printed | Table 1 in text.md |
| f3 | focal length of surfaces 7 to 8 |  | 118.16 | mm | 0.05 | printed | Table 1 in text.md |
| image_distance | distance from the last surface to the image |  | 57.67 | mm | 0.05 | printed | Table 1 in text.md |
| magnification | magnification, absolute value |  | 0.2 |  | 0.001 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 3 is printed as 23.0 (in the table and in the claim)
  and taken as 28.8. Then the focal length is 198.04 mm, the working distance 57.67 mm and the
  magnification 0.2000, all exactly as printed. As printed the focal length is 185.2 mm and the
  image distance 82.6 mm.
- The surfaces are counted from the image side, that is from the screen, as in the patent. The
  object of this table is therefore the screen, 999.876 mm in front of surface 1, and its image lies
  on the part to be examined, at the printed working distance. The printed magnification is 5; from
  the screen to the part it is 1/5.
- The table was read by an AI from the text of the patent and traced before it was taken.
