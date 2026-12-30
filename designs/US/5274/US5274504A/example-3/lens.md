# Zoom lens, 3 elements, 36.2 to 67.7 mm, f/4.63 to 8.77

- lens: US5274504A/example-3
- source: US5274504A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.7
- f_number: 4.63 to 8.77
- half_field_deg: 30.8 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 3 elements and 3 aspheric
surfaces. The focal length is 36.2 to 67.7 mm at f/4.63 to 8.77, with a half field of 30.8 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d6 | d8 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.63 | 30.8 | 3.16 | 1 | 26.96 | 4.451156 |
| 2 | 51.92 | not given | not given | 3.58 | 7.57 | 12.84 | 20.03321 |
| 3 | 67.7 | 8.77 | 17.7 | 3.73 | 8.18 | 8.28 | 35.53919 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.7 | 1.8 | 1.80518 / 25.4 | element 1, asphere |
| 2 | 18.01 | d2 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | 276.31 | 4 | 1.49831 / 65 | element 2 |
| 5 | -11.26 | d5 | air | asphere |
| 6 | infinity | d6 | air |  |
| 7 | -14.5 | 1.7 | 1.6968 / 55.5 | element 3, asphere |
| 8 | -54.09 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.19E-04 | -9.71E-07 | -1.28E-08 | 0 |
| 5 | 0 | -3.74E-05 | -2.4E-07 | 2.72E-09 | -7.32E-11 |
| 7 | 0 | -3.65E-06 | 8.59E-08 | 4.22E-10 | 3.09E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 51.92 | mm | 0.208 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- Surface 6 is a flare stop: a plane with no glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
