# Zoom lens for compact cameras, 2 elements, 35 to 49.97 mm, f/11 to 15.7

- lens: US5473473A/example-4
- source: US5473473A
- example: Example 4 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 49.97
- f_number: 11 to 15.7
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for compact cameras by Eastman Kodak Company from the patent "Two element plastic zoom
camera lens". It has 2 elements and 3 aspheric surfaces. The focal length is 35 to 49.97 mm at f/11
to 15.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm); the Abbe number is printed beside it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it. The text only says
  that it is in front of the lens.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d2 | d4 |
|---|---|---|---|---|
| 1 | 35 | 11 | 25.751 | 7.57 |
| 2 | 42.65 | 13.4 | 16.628 | 22.49 |
| 3 | 49.97 | 15.7 | 10.522 | 36.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.355 | 3.3 | 1.492 / 57.4 | element 1, asphere |
| 2 | -6.757 | d2 | air | asphere |
| 3 | -22.4118 | 2 | 1.492 / 57.4 | element 2, asphere |
| 4 | -100.678 | d4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -46.929277 | -6.108431E-03 | 8.978951E-04 | -1.124789E-04 |
| 2 | 0 | -3.201587E-04 | -1.153188E-05 | 0 |
| 3 | 0 | -2.055898E-05 | -5.733013E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.3 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.57 | mm | 0.35 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 42.65 | mm | 0.3 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.49 | mm | 0.35 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 49.97 | mm | 0.3 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 36.74 | mm | 0.35 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths and back focal lengths are up to 0.5 % longer than the printed ones.
  The printed ones seem to belong to a mean of several wavelengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
