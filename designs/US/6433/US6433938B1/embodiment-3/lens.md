# Zoom lens, 11 elements, 28.974 to 135.273 mm, f/4.777 to 7.238

- lens: US6433938B1/embodiment-3
- source: US6433938B1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.974 to 135.273
- f_number: 4.777 to 7.238
- half_field_deg: 38.2 to 8.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 28.974 to 135.273 mm at f/4.777 to 7.238, with a half field
of 38.2 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.974 | 4.777 | 38.2 | 0.941 | 20.678 | 7.247 | 38.979 |
| 2 | 62.3 | 6.203 | 18.5 | 16.799 | 9.584 | 3.371 | 57.084 |
| 3 | 135.273 | 7.238 | 8.75 | 34.904 | 1.136 | 0.981 | 69.031 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.235 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 65.318 | 7 | 1.48749 / 70.23 | element 2 |
| 3 | -233.902 | 0.25 | air |  |
| 4 | 47.467 | 5 | 1.741 / 52.64 | element 3 |
| 5 | 126.603 | d5 | air |  |
| 6 | 147.095 | 1.75 | 1.7725 / 49.6 | element 4 |
| 7 | 15.149 | 5.44 | air | asphere |
| 8 | -30.189 | 1.7 | 1.72916 / 54.68 | element 5 |
| 9 | 34.694 | 0.2 | air |  |
| 10 | 28.963 | 3.25 | 1.84666 / 23.78 | element 6 |
| 11 | -144.835 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 30.63 | 2.8 | 1.48749 / 70.23 | element 7 |
| 14 | -88.234 | 0.25 | air |  |
| 15 | 28.578 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -368.468 | 1 | air |  |
| 17 | -38.957 | 1.54 | 1.84666 / 23.78 | element 9 |
| 18 | 735.609 | d18 | air |  |
| 19 | 41.204 | 5.6 | 1.56384 / 60.67 | element 10 |
| 20 | -39.891 | 9.871 | air |  |
| 21 | -29.119 | 1.7 | 1.79952 / 42.22 | element 11 |
| 22 | -55.173 | d22 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.8739E-07 | -4.2944E-09 | 2.9606E-10 | 4.1414E-14 |
| 22 | 0 | 2.5331E-05 | 1.03E-07 | -6.3982E-10 | 3.3047E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.974 | mm | 0.116 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.979 | mm | 0.173844 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 62.3 | mm | 0.249 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 57.084 | mm | 0.3738 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 135.273 | mm | 0.541 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 69.031 | mm | 0.811638 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two powers of ten lost their sign in print or in the text ("10^7" is read as 10^-7).
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0042 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
