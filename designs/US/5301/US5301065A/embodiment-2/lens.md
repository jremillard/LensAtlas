# Zoom lens, 4 elements, 39.48 to 57.97 mm, f/6 to 8.9

- lens: US5301065A/embodiment-2
- source: US5301065A
- example: Second embodiment in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.48 to 57.97
- f_number: 6 to 8.9
- wavelength_um: 0.5876
- reading: AI

## Description

A simple zoom lens for lens-shutter cameras by the Industrial Technology Research Institute of
Taiwan, from the patent "Compact zoom lens system". It has only four lenses in two groups. The two
plastic lenses have aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 39.48 | 6 | 15.089 | 10.61993 |
| 2 | 44.98 | 6.9 | 12.503 | 16.59828 |
| 3 | 57.97 | 8.9 | 8.34 | 30.72002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.806 | 1 | 1.7666 / 28.2 | element 1 |
| 2 | -33.276 | 3.5 | air |  |
| 3 | 19.634 | 3 | 1.492 / 57.2 | element 2, asphere |
| 4 | -13.396 | d4 | air | asphere |
| 5 | 41.429 | 2.45 | 1.492 / 57.2 | element 3 |
| 6 | 28.584 | 8.29 | air | asphere |
| 7 | -9.639 | 1 | 1.834 / 37.2 | element 4 |
| 8 | -14.839 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.4344E-05 | -6.7671E-07 | 9.188E-08 | -2.1076E-09 |
| 4 | 0 | 1.1121E-04 | -2.5409E-06 | 2.2953E-07 | -5.552E-09 |
| 6 | 0 | -6.9582E-05 | 7.0969E-07 | -2.0378E-08 | 1.2684E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.48 | mm | 0.158 | printed | Second embodiment in text.md |
| f_2 | focal length | position 2 | 44.98 | mm | 0.18 | printed | Second embodiment in text.md |
| f_3 | focal length | position 3 | 57.97 | mm | 0.232 | printed | Second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed.
- The coefficient A8 of surface 3 is printed 0.9188 x 10^-8. With it the light at the edge of the
  beam misses the focus by 3 to 7 mm. With 10^-7, and with no other single change, it is sharp (0.1
  to 0.2 mm), so this value is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
