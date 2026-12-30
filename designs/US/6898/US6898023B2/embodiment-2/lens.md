# Zoom lens, 6 elements, 3.35 to 6.44 mm, f/2.86 to 4.22

- lens: US6898023B2/embodiment-2
- source: US6898023B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 6.44
- f_number: 2.86 to 4.22
- half_field_deg: 30.65 to 15.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 3.35 to 6.44 mm at f/2.86 to 4.22, with a half field of 30.65 to 15.9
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.35 | 2.86 | 30.65 | 1.2 | 5.7 | 5.007 | 1 |
| 2 | 4.75 | 3.5 | 21.5 | 2.323 | 2.2 | 7.384 | 1 |
| 3 | 6.44 | 4.22 | 15.9 | 1.253 | 0.93 | 9.724 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -315.429 | 1.25 | 1.50914 / 56.4 | element 1 |
| 2 | 4.214 | 1.7 | air | asphere |
| 3 | infinity | 4.8 | 1.50914 / 56.4 | prism, drawn straight |
| 4 | infinity | d4 | air |  |
| 5 | -7.52 | 1.25 | 1.50914 / 56.4 | element 2 |
| 6 | -37.321 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 6.026 | 2.1 | 1.58385 / 30.3 | element 3, asphere |
| 9 | -9.646 | 0.2 | air |  |
| 10 | 6.81 | 1.85 | 1.5168 / 64.2 | element 4 |
| 11 | -6.81 | 0 | air |  |
| 12 | -6.81 | 0.8 | 1.80518 / 25.5 | element 5 |
| 13 | 4.447 | 1 | air |  |
| 14 | 9.569 | 2 | 1.50914 / 56.4 | element 6 |
| 15 | -5.857 | d15 | air |  |
| 16 | infinity | 1.2 | 1.5168 / 64.2 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.141939 | -1.39948E-03 | -3.359319E-05 | 4.537005E-06 | -8.650274E-07 |
| 8 | -1.278443 | -5.958167E-04 | 6.184371E-05 | -2.760339E-06 | -9.278021E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.35 | mm | 0.0134 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.0201 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 4.75 | mm | 0.019 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.0285 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 6.44 | mm | 0.0258 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.03864 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 11 and 12 are cemented; the patent lists both, with a space of zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
