# Zoom lens, 9 elements, 21.5 to 34.5 mm, f/3.5

- lens: US4540249A/embodiment-1
- source: US4540249A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.5 to 34.5
- f_number: 3.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens". It has 9 elements and 1
aspheric surface. The focal length is 21.5 to 34.5 mm at f/3.5, with a half field of 45 degrees. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d19 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 21.5 | 3.5 | 22.84 | 36.63 | 45 |
| 2 | 34.5 | 3.5 | 0.84 | 49.99 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.542 | 2.4 | 1.79668 / 45.5 | element 1 |
| 2 | 19.41 | 4.35 | air |  |
| 3 | 29.211 | 2 | 1.49823 / 59.2 | element 2, asphere |
| 4 | 23.432 | 4 | air |  |
| 5 | 50.77 | 2 | 1.79668 / 45.5 | element 3 |
| 6 | 22.769 | 4.02 | air |  |
| 7 | 31.521 | 5 | 1.72825 / 28.3 | element 4 |
| 8 | 422.7 | d8 | air |  |
| 9 | 83.264 | 3.5 | 1.67025 / 57.6 | element 5 |
| 10 | -127.798 | 1 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 22.5 | 10 | 1.48749 / 70.2 | element 6 |
| 13 | -194.056 | 6 | air |  |
| 14 | -24.176 | 1.5 | 1.79504 / 28.6 | element 7 |
| 15 | 35.085 | 2 | air |  |
| 16 | -131.908 | 3.5 | 1.50137 / 56.5 | element 8 |
| 17 | -16.629 | 0.4 | air |  |
| 18 | 67.766 | 3 | 1.5168 / 64.1 | element 9 |
| 19 | -45.769 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.947E-05 | 2.18E-08 | 6.129E-11 | 4.3E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.63 | mm | 0.1 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 49.99 | mm | 0.1 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field at the short end is half of the 90 degrees that the text names for all the
  embodiments ("90 degrees or greater").
- Surface 11 has the printed radius .000 and air on both sides. It is read as the plane of the
  diaphragm.
- The text does not print the formula of the asphere. C4 to C10 are used as the terms of the height
  to the power 4 to 10 on a spherical surface.
- The aspheric lens is of plastic (methacrylic resin).
- The table was read by an AI from the text of the patent and traced before it was taken.
