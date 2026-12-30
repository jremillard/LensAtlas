# Zoom lens, 5 elements, 39 to 78 mm, f/4.1 to 8.2

- lens: US5663837A/lens-table-5
- source: US5663837A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 78
- f_number: 4.1 to 8.2
- half_field_deg: 28.4 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Lens system". It has 5 elements and 3 aspheric
surfaces. The focal length is 39 to 78 mm at f/4.1 to 8.2, with a half field of 28.4 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 28.4 | 11.6 | 12.09639 |
| 2 | 50 | 5.3 | 23.1 | 7.34 | 23.35534 |
| 3 | 78 | 8.2 | 15.5 | 1.88 | 52.15292 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -330.236 | 1.5 | 1.6175 / 30.8 | element 1 |
| 2 | 44.061 | 0.3 | air |  |
| 3 | 20.849 | 3.2 | 1.58518 / 30.2 | element 2, asphere |
| 4 | 17.251 | 2.35 | air | asphere |
| 5 | 71.943 | 3.2 | 1.5186 / 70 | element 3 |
| 6 | -10.925 | 2.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -38.225 | 2.3 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -20.408 | 4.25 | air |  |
| 10 | -11.063 | 1.5 | 1.717 / 48 | element 5 |
| 11 | -56.855 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.6309 | -3.043E-04 | -4.079E-06 | -9.347E-09 | -1.064E-11 |
| 4 | -0.7856 | -1.649E-04 | -3.011E-06 | 2.809E-08 | 1.755E-10 |
| 8 | -0.7009 | 4.087E-05 | 4.031E-07 | -3.068E-09 | 3.344E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints .kappa. = 1 + K. The table has K.
- The heads of the aspheric terms name the 1st, 2nd and 8th surface. The asterisks in the table
  stand at surfaces 3, 4 and 8, the plastic lens, as in Embodiments 4 and 6. So the terms belong to
  surfaces 3 and 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
