# Zoom lens behind a camera dome, 13 elements, 3.47 to 137.06 mm, f/1.65 to 5.13

- lens: US8254042B2/embodiment-2
- source: US8254042B2
- example: Numerical embodiment 2, table 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.47 to 137.06
- f_number: 1.65 to 5.13
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a monitoring camera by Canon from the patent "Imaging apparatus". It looks out
through a dome of plastic. The dome is a weak negative lens and spoils the image at the tele end; a
weak lens behind it makes up for it. The main lens is the one of embodiment 1; the dome and the
correcting lens differ.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.25.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d11 | d16 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.47 | 1.65 | 0.52 | 30.5 | 9.06 | 9.94 | 1.176379 |
| 2 | 35.38 | 2.24 | 23.56 | 7.46 | 3.3 | 15.7 | 1.179367 |
| 3 | 137.06 | 5.13 | 29.32 | 1.7 | 17.61 | 1.38 | 1.190241 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.2 | 2 | 1.492 / 58 | element 1 |
| 2 | 64.2 | 6.4 | air |  |
| 3 | 57.8 | 2.05 | 1.492 / 58 | element 2 |
| 4 | 58.2 | 4.95 | air |  |
| 5 | 99.207 | 1.7 | 1.80518 / 25.4 | element 3 |
| 6 | 41.142 | 5.45 | 1.48749 / 70.2 | element 4 |
| 7 | -325.945 | 0.17 | air |  |
| 8 | 43.541 | 3.4 | 1.48749 / 70.2 | element 5 |
| 9 | 298.33 | 0.17 | air |  |
| 10 | 26.891 | 3.25 | 1.60311 / 60.6 | element 6 |
| 11 | 65.488 | d11 | air |  |
| 12 | 50.09 | 0.7 | 2.00060 / 25.5 | element 7 |
| 13 | 5.971 | 3.51 | air |  |
| 14 | -17.285 | 0.6 | 1.58313 / 59.4 | element 8 |
| 15 | 7.69 | 2.8 | 1.92286 / 18.9 | element 9 |
| 16 | 43.001 | d16 | air |  |
| 17 | infinity | 1.3 | air | stop |
| 18 | 22.573 | 2.7 | 1.58313 / 59.4 | element 10, asphere |
| 19 | 215.489 | d19 | air | asphere |
| 20 | 15.337 | 2.7 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -53.052 | 0.33 | air | asphere |
| 22 | 123.556 | 0.6 | 1.84666 / 23.8 | element 12 |
| 23 | 11.628 | 3.6 | 1.51742 / 52.4 | element 13 |
| 24 | -15.274 | d24 | air |  |
| 25 | infinity | 0.3 | 1.51400 / 70.0 | plate |
| 26 | infinity | 1.51 | air |  |
| 27 | infinity | 0.8 | 1.54400 / 60.0 | plate |
| 28 | infinity | 0.6 | air |  |
| 29 | infinity | 0.75 | 1.49000 / 70.0 | plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0.07355 | -8.726E-05 | 0 | 0 | 0 |
| 19 | 722.6 | -6.549E-05 | 4.12E-07 | 0 | 0 |
| 20 | -1.294 | -4.795E-05 | 1.775E-07 | 2.179E-09 | -3.479E-11 |
| 21 | -34.32 | 3.512E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.47 | mm | 0.0139 | printed | lens table of Numerical embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 35.38 | mm | 0.142 | printed | lens table of Numerical embodiment 2, table 2 in text.md |
| f_3 | focal length | position 3 | 137.06 | mm | 0.548 | printed | lens table of Numerical embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Element 1 is the dome, element 2 the correcting lens. The main lens of table 1 follows.
- The patent prints no distance from the last plate to the image. The last thickness is the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
