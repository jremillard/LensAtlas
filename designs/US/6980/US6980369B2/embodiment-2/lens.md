# Zoom lens, 5 elements, 2.49 to 4.75 mm, f/2.87 to 3.98

- lens: US6980369B2/embodiment-2
- source: US6980369B2
- example: Embodiment 2 (tables 5 to 8) in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.49 to 4.75
- f_number: 2.87 to 3.98
- half_field_deg: 34.2 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 2.49 to 4.75 mm at f/2.87 to 3.98, with a half field of 34.2 to 17.7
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

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 2.49 | 2.87 | 34.2 | 5.222 | 0.9 | 2.126 | 0.9880251 |
| 2 | 3.74 | 3.57 | 22.55 | 2.441 | 4.007 | 1.8 | 0.9727942 |
| 3 | 4.75 | 3.98 | 17.7 | 0.827 | 5.562 | 1.859 | 0.9555977 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.984 | 1.25 | 1.50914 / 56.4 | element 1 |
| 2 | 3.271 | 1.85 | air | asphere |
| 3 | 16.03 | 5.22 | 1.50914 / 56.4 | element 2 |
| 4 | 11.101 | 0.1 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 6.756 | 1.6 | 1.50914 / 56.4 | element 3, asphere |
| 8 | -6.318 | d8 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 7.412 | 1.2 | 1.50914 / 56.4 | element 4, asphere |
| 11 | -8.973 | d11 | air | asphere |
| 12 | infinity | 1.2 | 1.5168 / 64.2 | element 5 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3591807 | 5.378562E-04 | -4.157615E-05 | 1.564847E-05 | -7.562599E-07 |
| 7 | -3.4325882 | 3.362041E-04 | 1.331683E-04 | -2.554408E-05 | 4.363894E-07 |
| 10 | 11.485404 | -5.600831E-03 | -1.623345E-04 | -7.061015E-06 | 1.264245E-06 |
| 11 | -6.4962016 | 6.513158E-06 | -5.137632E-06 | 3.529252E-07 | 2.47752E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.49 | mm | 0.00996 | printed | Embodiment 2 (tables 5 to 8) in text.md |
| f_2 | focal length | position 2 | 3.74 | mm | 0.015 | printed | Embodiment 2 (tables 5 to 8) in text.md |
| f_3 | focal length | position 3 | 4.75 | mm | 0.019 | printed | Embodiment 2 (tables 5 to 8) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has epsilon = 1. The constant K of the table below is
  that number minus 1. Rays prove it: the picture is then several times as sharp towards the edge.
- The patent lists several aperture stops. The one of surface 6, at the second group, sets the
  F-number, as the text says. The others only cut off stray rays.
- The patent gives the object distance 500. The printed focal lengths follow with the spaces of the
  table. The file has the object at infinity.
- The patent calls the space in front of the third group D9 in table 8 and D8 in table 6, and the
  last variable space D12 and D11. The file counts as table 6 does.
- The table was read by an AI from the text of the patent and traced before it was taken.
