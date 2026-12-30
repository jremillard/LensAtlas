# Zoom lens, 4 elements, 39.48 to 57.97 mm, f/6 to 8.9

- lens: US5301065A/embodiment-3
- source: US5301065A
- example: Third embodiment in text.md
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
| 1 | 39.48 | 6 | 15.455 | 10.08038 |
| 2 | 44.98 | 6.9 | 12.65 | 16.28256 |
| 3 | 57.97 | 8.9 | 8.134 | 30.93514 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.874 | 1 | 1.7552 / 27.5 | element 1 |
| 2 | -29.724 | 3.43 | air |  |
| 3 | 20.752 | 3 | 1.492 / 57.2 | element 2 |
| 4 | -13.987 | d4 | air | asphere |
| 5 | 39.552 | 3 | 1.492 / 57.2 | element 3 |
| 6 | 25.102 | 7.966 | air | asphere |
| 7 | -10 | 1 | 1.834 / 37.2 | element 4 |
| 8 | -14.7 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.16861E-04 | -2.0453E-06 | 1.45437E-07 | -3.62076E-09 |
| 6 | 0 | -5.29167E-05 | 5.45541E-07 | -1.29874E-08 | 7.71507E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.48 | mm | 0.158 | printed | Third embodiment in text.md |
| f_2 | focal length | position 2 | 44.98 | mm | 0.18 | printed | Third embodiment in text.md |
| f_3 | focal length | position 3 | 57.97 | mm | 0.232 | printed | Third embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed.
- The coefficient A10 of surface 6 is printed 0.771507 x 10^-3, which no real lens face could have.
  The second embodiment has 10^-9 there; -10 is used here because the light on the axis is then
  sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
