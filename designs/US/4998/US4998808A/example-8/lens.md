# Zoom lens, 9 elements, 35.9995 to 78.001 mm, f/3.6 to 7.8

- lens: US4998808A/example-8
- source: US4998808A
- example: Example 8 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9995 to 78.001
- f_number: 3.6 to 7.8
- half_field_deg: 30.35 to 15.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 35.9995 to 78.001 mm at f/3.6 to 7.8, with a half field
of 30.35 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 35.9995 | 3.6 | 30.35 | 2.518 | 10.0856 | 9.6062 |
| 2 | 54.9996 | not given | not given | 2.518 | 4.5091 | 27.4444 |
| 3 | 78.001 | 7.8 | 15.55 | 2.518 | 1.3934 | 49.039 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.116 | 3.3 | 1.54814 / 45.9 | element 1 |
| 2 | 32.991 | 2.08 | air |  |
| 3 | -24.979 | 1.7 | 1.79668 / 45.4 | element 2 |
| 4 | 13.126 | 0.4 | air |  |
| 5 | 16.161 | 5.5 | 1.5168 / 64.1 | element 3 |
| 6 | -30.605 | 0.2 | air |  |
| 7 | 27.335 | 4.6 | 1.53172 / 49 | element 4 |
| 8 | -10.895 | 1.7 | 1.80458 / 25.5 | element 5 |
| 9 | -15.302 | d9 | air |  |
| 10 | 218.227 | 1.2 | 1.5168 / 64.1 | element 6 |
| 11 | -108.027 | d11 | air |  |
| 12 | -37.337 | 2.8 | 1.78472 / 25.8 | element 7 |
| 13 | -15.804 | 1.8 | air |  |
| 14 | -14.848 | 1 | 1.80458 / 25.5 | element 8 |
| 15 | -40.004 | 2.6 | air |  |
| 16 | -13.934 | 1.2 | 1.6968 / 55.6 | element 9 |
| 17 | -72.667 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9995 | mm | 0.144 | printed | Example 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.6062 | mm | 0.215997 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 54.9996 | mm | 0.22 | printed | Example 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.4444 | mm | 0.3299976 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 78.001 | mm | 0.312 | printed | Example 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.039 | mm | 0.468006 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
