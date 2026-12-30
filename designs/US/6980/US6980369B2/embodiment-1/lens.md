# Zoom lens, 5 elements, 2.47 to 4.76 mm, f/2.9 to 4.21

- lens: US6980369B2/embodiment-1
- source: US6980369B2
- example: Embodiment 1 (tables 1 to 4) in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.47 to 4.76
- f_number: 2.9 to 4.21
- half_field_deg: 34.2 to 17.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 2.47 to 4.76 mm at f/2.9 to 4.21, with a half field of 34.2 to 17.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.47 | 2.9 | 34.2 | 5.122 | 1 | 1.834 | 1.058243 |
| 2 | 3.72 | 3.68 | 22.5 | 2.693 | 4.243 | 1.02 | 1.064962 |
| 3 | 4.76 | 4.21 | 17.55 | 1.323 | 5.924 | 0.709 | 1.058345 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.786 | 1.25 | 1.50914 / 56.4 | element 1 |
| 2 | 3.126 | 1.85 | air | asphere |
| 3 | 14.452 | 5.22 | 1.50914 / 56.4 | element 2 |
| 4 | 9.88 | 0.2 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 6.12 | 1.6 | 1.63854 / 55.5 | element 3 |
| 8 | -8.645 | 0 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 0 | air |  |
| 11 | 7.664 | 1.2 | 1.50914 / 56.4 | element 4, asphere |
| 12 | -13.434 | d12 | air | asphere |
| 13 | infinity | 1.2 | 1.5168 / 64.2 | element 5 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3181748 | 4.459738E-04 | -2.997761E-05 | 1.056667E-05 | -6.845855E-07 |
| 11 | 3.1598439 | 1.051034E-04 | 2.038691E-05 | 1.32926E-06 | 1.077672E-07 |
| 12 | -106 | 2.045692E-04 | 2.943509E-04 | 7.675596E-07 | 9.345067E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.47 | mm | 0.00988 | printed | Embodiment 1 (tables 1 to 4) in text.md |
| f_2 | focal length | position 2 | 3.72 | mm | 0.0149 | printed | Embodiment 1 (tables 1 to 4) in text.md |
| f_3 | focal length | position 3 | 4.76 | mm | 0.019 | printed | Embodiment 1 (tables 1 to 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has epsilon = 1. The constant K of the table below is
  that number minus 1. Rays prove it: the picture is then several times as sharp towards the edge.
- The patent lists several aperture stops. The one of surface 6, at the second group, sets the
  F-number, as the text says. The others only cut off stray rays.
- The patent gives the object distance 600. The printed focal lengths follow with the spaces of the
  table. The file has the object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
