# Zoom lens, 5 elements, 3.35 to 6.43 mm, f/2.89 to 3.94

- lens: US6985305B2/embodiment-1
- source: US6985305B2
- example: Embodiment 1, tables 1 to 4 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 6.43
- f_number: 2.89 to 3.94
- half_field_deg: 30.65 to 15.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 3.35 to 6.43 mm at f/2.89 to 3.94, with a half field of 30.65 to 15.55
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

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.35 | 2.89 | 30.65 | 7.395 | 1 | 0.885 | 1 |
| 2 | 5 | 3.41 | 20 | 3.367 | 3.713 | 2.2 | 1 |
| 3 | 6.43 | 3.94 | 15.55 | 1.264 | 4.45 | 3.567 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -105.256 | 1.25 | 1.50914 / 56.4 | element 1 |
| 2 | 3.725 | 1.7 | air | asphere |
| 3 | infinity | 4.8 | 1.58385 / 30.3 | plate |
| 4 | infinity | d4 | air |  |
| 5 | 14.566 | 1.8 | 1.50914 / 56.4 | element 2, asphere |
| 6 | -13.487 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 4.291 | 2.5 | 1.50914 / 56.4 | element 3, asphere |
| 9 | -27.904 | 0.8 | air |  |
| 10 | -50 | 1.5 | 1.58385 / 30.3 | element 4 |
| 11 | 6.916 | 0.9 | air |  |
| 12 | 12.944 | 1.5 | 1.50914 / 56.4 | element 5, asphere |
| 13 | 14.26 | d13 | air |  |
| 14 | infinity | 1.2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.0278 | -1.58156E-03 | 1.20459E-04 | -5.29088E-06 | -1.0851E-06 |
| 5 | 13.15 | 9.51305E-05 | 4.85233E-05 | -2.82705E-05 | -1.49929E-06 |
| 8 | -1 | 5.8188E-04 | 7.72949E-05 | -2.91369E-06 | 6.16356E-07 |
| 12 | 0 | -6.06802E-03 | -6.72632E-06 | 1.08011E-05 | -2.05541E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.35 | mm | 0.0134 | printed | Embodiment 1, tables 1 to 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.0201 | printed | Embodiment 1, tables 1 to 4 in text.md |
| f_2 | focal length | position 2 | 5 | mm | 0.02 | printed | Embodiment 1, tables 1 to 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.03 | printed | Embodiment 1, tables 1 to 4 in text.md |
| f_3 | focal length | position 3 | 6.43 | mm | 0.0257 | printed | Embodiment 1, tables 1 to 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.03858 | printed | Embodiment 1, tables 1 to 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- A right-angle prism (surfaces 3 and 4) folds the path; it is unfolded here to a plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
