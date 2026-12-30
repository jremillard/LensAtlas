# Zoom lens, 13 elements, 3.611 mm, f/2.39

- lens: US8493666B2/example-5
- source: US8493666B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.611
- f_number: 2.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 3.611 mm at f/2.39.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.09 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.306 | 1.2 | 1.8061 / 33.3 | element 1 |
| 2 | 56.209 | 6.3 | 1.59282 / 68.6 | element 2 |
| 3 | -427.337 | 0.18 | air |  |
| 4 | 47.706 | 3.1 | 1.497 / 81.5 | element 3 |
| 5 | 120.064 | 0.5 | air |  |
| 6 | 135.563 | 0.7 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.226 | 6.12 | air | asphere |
| 8 | -34.247 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 27.949 | 0.2 | air |  |
| 10 | 18.064 | 1.85 | 1.92286 / 18.9 | element 6 |
| 11 | 117.275 | 27.58 | air |  |
| 12 | infinity | 14.47 | air |  |
| 13 | 9.83 | 4.35 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -70.795 | 0.84 | air | asphere |
| 15 | 43.219 | 0.6 | 1.64769 / 33.8 | element 8 |
| 16 | 10.161 | 0.35 | air |  |
| 17 | 13.563 | 0.7 | 1.804 / 46.6 | element 9 |
| 18 | 8.515 | 2.6 | 1.48749 / 70.2 | element 10 |
| 19 | -24.771 | 0.3 | air |  |
| 20 | infinity | 1.8 | air |  |
| 21 | 47.53 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 16.022 | 3.52 | air |  |
| 23 | 18.573 | 2.85 | 1.7859 / 44.2 | element 12 |
| 24 | -29.299 | 0.6 | 1.94595 / 18 | element 13 |
| 25 | -278.431 | 7.71 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 45.6708 | 1.51738E-05 | -2.00294E-08 | 1.72932E-11 | 0 |
| 7 | -0.0189235 | 1.71666E-07 | -6.08488E-07 | 2.01545E-09 | 0 |
| 13 | -0.266277 | -6.3612E-05 | -4.97651E-07 | -1.24558E-08 | 2.62605E-10 |
| 14 | -36.3265 | 3.23736E-05 | -6.83837E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.611 | mm | 0.0144 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 12, 20, 22, 25, 27 of the patent is variable. The lens is given at
  one setting only, the first that the patent prints.
