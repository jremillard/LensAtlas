# Zoom lens, 13 elements, 17.51 to 38.5 mm, f/4.1

- lens: US7151636B2/embodiment-3
- source: US7151636B2
- example: Numerical embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 38.5
- f_number: 4.1
- half_field_deg: 51 to 29.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 13 elements and 3
aspheric surfaces. The focal length is 17.51 to 38.5 mm at f/4.1, with a half field of 51 to 29.35
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.51 | 4.1 | 51 | 13.74 | 24.65 | 1.01 | 10.95 | 39.72841 |
| 2 | 28 | not given | not given | 13.74 | 11.15 | 6.28 | 5.68 | 49.3021 |
| 3 | 38.5 | 4.1 | 29.35 | 13.74 | 5.55 | 10.73 | 1.22 | 58.86589 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1381.812 | 3.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 20.079 | d2 | air |  |
| 3 | -119.765 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 26.434 | 1.32 | air | asphere |
| 5 | 23.868 | 4.35 | 1.84666 / 23.9 | element 3 |
| 6 | 50.526 | d6 | air |  |
| 7 | infinity | 0.5 | air |  |
| 8 | 36.74 | 1.2 | 1.84666 / 23.9 | element 4 |
| 9 | 20.162 | 4.99 | 1.51633 / 64.1 | element 5 |
| 10 | -54.769 | 0.15 | air |  |
| 11 | 33.954 | 3.19 | 1.6779 / 55.3 | element 6 |
| 12 | -122.644 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | -50.807 | 1 | 1.863 / 41.5 | element 7 |
| 15 | 51.18 | 0.67 | air |  |
| 16 | 161.213 | 1 | 1.72342 / 38 | element 8 |
| 17 | 17.174 | 3.49 | 1.80518 / 25.4 | element 9 |
| 18 | -4559.135 | d18 | air |  |
| 19 | 55.808 | 5.68 | 1.48749 / 70.2 | element 10 |
| 20 | -25.763 | 0.5 | 1.57159 / 13.5 | element 11 |
| 21 | -30.372 | 0.15 | air | asphere |
| 22 | 134.832 | 1.2 | 1.834 / 37.2 | element 12 |
| 23 | 18.611 | 6.95 | 1.48749 / 70.2 | element 13 |
| 24 | -56.393 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.541946E-05 | -1.703973E-08 | 1.550544E-11 | -3.917946E-15 |
| 4 | 0 | 1.588787E-05 | -1.398091E-08 | 7.979067E-11 | 0 |
| 21 | 0 | 8.893654E-06 | 4.019287E-08 | -2.818461E-10 | 7.97137E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.51 | mm | 0.07 | printed | Numerical embodiment 3 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | Numerical embodiment 3 in text.md |
| f_3 | focal length | position 3 | 38.5 | mm | 0.154 | printed | Numerical embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layers of index 1.57 to 1.60 with an Abbe number near 13 are a resin with tiny ITO particles
  (indium tin oxide), which corrects the color.
- The table was read by an AI from the text of the patent and traced before it was taken.
