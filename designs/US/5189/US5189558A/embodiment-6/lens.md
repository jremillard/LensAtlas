# Zoom lens, 10 elements, 6.9 to 38.8 mm, f/1.45 to 2.23

- lens: US5189558A/embodiment-6
- source: US5189558A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 38.8
- f_number: 1.45 to 2.23
- half_field_deg: 24.5 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 10 elements and 2 aspheric surfaces. The focal length is 6.9 to 38.8 mm at f/1.45 to
2.23, with a half field of 24.5 to 4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by P = 1 + K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 1.45 | 24.5 | 0.9 | 11.636 | 4.465 | 3.521 | 0.1295805 |
| 2 | 16.362 | not given | not given | 6.827 | 5.708 | 2.7 | 5.287 | 0.1294937 |
| 3 | 38.8 | 2.23 | 4.6 | 11.236 | 1.3 | 5.987 | 2 | 0.1278612 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.6262 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 21.8337 | 4.6 | 1.60311 / 60.7 | element 2 |
| 3 | -53.5341 | 0.15 | air |  |
| 4 | 14.4337 | 2.9 | 1.60311 / 60.7 | element 3 |
| 5 | 33.804 | d5 | air |  |
| 6 | -152.2103 | 0.9 | 1.6968 / 55.52 | element 4 |
| 7 | 6.5436 | 2.3 | air |  |
| 8 | -9.8267 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 8.4818 | 1.9 | 1.84666 / 23.78 | element 6 |
| 10 | 45.4524 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 10.0679 | 3.6 | 1.58913 / 60.97 | element 7, asphere |
| 13 | -62.2959 | 0.15 | air |  |
| 14 | 8.9432 | 4 | 1.72 / 50.25 | element 8 |
| 15 | -71.7917 | 0.15 | air |  |
| 16 | -202.7666 | 0.8 | 1.80518 / 25.43 | element 9 |
| 17 | 5.4043 | d17 | air |  |
| 18 | 7.7606 | 3.3 | 1.58913 / 60.97 | element 10, asphere |
| 19 | -41.3529 | d19 | air |  |
| 20 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.5714E-04 | -1.8163E-06 | 7.0381E-09 |
| 18 | 0 | -2.2486E-04 | -5.0608E-06 | 2.7776E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.0276 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 16.362 | mm | 0.0654 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two powers of ten are damaged in the text: A4 of surface 12 (0.15714 x 10^|3) is read as 10^-3,
  and A8 of surface 18 (0.27776 x 10^31) as 10^-7. Of all powers this one gives the sharpest image.
- The table was read by an AI from the text of the patent and traced before it was taken.
