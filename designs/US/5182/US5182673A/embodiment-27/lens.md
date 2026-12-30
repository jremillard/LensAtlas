# Zoom lens, 10 elements, 36 to 102.003 mm, f/2.58 to 5.83

- lens: US5182673A/embodiment-27
- source: US5182673A
- example: Embodiment 27 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.003
- f_number: 2.58 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36 to 102.003 mm at f/2.58 to 5.83,
with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 2.58 | 32.05 | 24.537 | 7.107443 |
| 2 | 60.6 | not given | not given | 9.646 | 16.88 |
| 3 | 102.003 | 5.83 | 11.75 | 0.8 | 33.32756 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.19 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 36.171 | 1.068 | air |  |
| 3 | 38.387 | 4.308 | 1.84666 / 23.83 | element 2 |
| 4 | 200.503 | d4 | air |  |
| 5 | 23.013 | 8.716 | 1.6 / 42.46 | element 3 |
| 6 | -41.373 | 0.8 | 1.8503 / 32.18 | element 4 |
| 7 | -92.635 | 0.1 | air |  |
| 8 | 22.418 | 8.246 | 1.57309 / 42.59 | element 5, asphere |
| 9 | -757.015 | 0.614 | air |  |
| 10 | -67.261 | 1 | 1.84666 / 23.83 | element 6 |
| 11 | 15.437 | 3.273 | 1.497 / 81.61 | element 7 |
| 12 | -161.713 | 1 | air |  |
| 13 | infinity | 9.884 | air | stop |
| 14 | 70.147 | 7.673 | 1.80518 / 25.46 | element 8 |
| 15 | -12.469 | 1 | 1.883 / 40.8 | element 9 |
| 16 | -260.008 | 6.3 | air |  |
| 17 | -13.884 | 1 | 1.755 / 52.32 | element 10, asphere |
| 18 | -37.51 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.304235 | -4.71204E-06 | -1.80152E-08 | -5.92379E-11 | 4.83631E-14 |
| 17 | -0.154324 | 8.7201E-06 | 1.50669E-07 | -1.20614E-09 | 7.4161E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 27 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 27 in text.md |
| f_3 | focal length | position 3 | 102.003 | mm | 0.408 | printed | Embodiment 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The number of surface 10 is printed as 11.
- Embodiment 38 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- The table was read by an AI from the text of the patent and traced before it was taken.
