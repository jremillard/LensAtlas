# Zoom lens with dome replacement lens of glass, 12 elements, 3.42 to 123 mm, f/1.65 to 4.83

- lens: US8254042B2/embodiment-6
- source: US8254042B2
- example: Numerical embodiment 6, table 5, with the correcting lens, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.42 to 123.02
- f_number: 1.65 to 4.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a monitoring camera by Canon from the patent "Imaging apparatus". It looks out
through a dome of plastic. The dome is a weak negative lens and spoils the image at the tele end; a
weak lens behind it takes its place when the camera is used without the dome. This file holds the
main lens of embodiment 5 with such a lens of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.25.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d9 | d14 | d17 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 3.42 | 1.65 | 0.53 | 26.24 | 12.25 | 11.73 | 0.994697 |
| 2 | 30.41 | 1.98 | 20.67 | 6.1 | 8.08 | 15.9 | 0.986472 |
| 3 | 123.02 | 4.83 | 25.82 | 0.94 | 20.78 | 3.2 | 1.003606 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.5 | 2 | 1.51633 / 64.1 | element 1 |
| 2 | 65.5 | 2.5 | air |  |
| 3 | 93.082 | 1.7 | 1.84666 / 23.8 | element 2 |
| 4 | 37.754 | 5.01 | 1.51633 / 64.1 | element 3 |
| 5 | -1064.85 | 0.2 | air |  |
| 6 | 39.488 | 3.58 | 1.51633 / 64.1 | element 4 |
| 7 | 477.037 | 0.2 | air |  |
| 8 | 25.639 | 2.83 | 1.69680 / 55.5 | element 5 |
| 9 | 56.001 | d9 | air |  |
| 10 | 50.079 | 0.7 | 2.00060 / 25.5 | element 6 |
| 11 | 5.922 | 3.46 | air |  |
| 12 | -19.963 | 0.6 | 1.62299 / 58.2 | element 7 |
| 13 | 7.191 | 2.8 | 1.92286 / 18.9 | element 8 |
| 14 | 43.93 | d14 | air |  |
| 15 | infinity | 1.07 | air | stop |
| 16 | 51.417 | 2.7 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -878.094 | d17 | air | asphere |
| 18 | 15.349 | 2.82 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -48.1 | 0.33 | air | asphere |
| 20 | 238.502 | 0.6 | 1.84666 / 23.8 | element 11 |
| 21 | 14.264 | 3.52 | 1.60311 / 60.1 | element 12 |
| 22 | -17.953 | d22 | air |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 1.1 | 1.54400 / 60.0 | plate |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.7 | 1.49000 / 70.0 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -0.8615 | -1.66E-04 | 0 | 0 | 0 |
| 17 | -72470 | -1.476E-04 | 8.375E-07 | 0 | 0 |
| 18 | -1.725 | -1.778E-05 | 9.327E-08 | 6.544E-10 | -1.978E-11 |
| 19 | 15.6 | 6.979E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.42 | mm | 0.0137 | printed | lens table of Numerical embodiment 6, table 5, with the correcting lens in text.md |
| f_2 | focal length | position 2 | 30.41 | mm | 0.122 | printed | lens table of Numerical embodiment 6, table 5, with the correcting lens in text.md |
| f_3 | focal length | position 3 | 123.02 | mm | 0.492 | printed | lens table of Numerical embodiment 6, table 5, with the correcting lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Element 1 is the correcting lens. The main lens of table 4 follows.
- The patent prints no distance from the last plate to the image. The last thickness is the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
