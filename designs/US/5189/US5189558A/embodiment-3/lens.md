# Zoom lens, 10 elements, 6.49 to 48.9 mm, f/1.4 to 2.2

- lens: US5189558A/embodiment-3
- source: US5189558A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 48.9
- f_number: 1.4 to 2.2
- half_field_deg: 25.9 to 3.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 10 elements and 1 aspheric surface. The focal length is 6.49 to 48.9 mm at f/1.4 to
2.2, with a half field of 25.9 to 3.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 1.4 | 25.9 | 1.3 | 15.095 | 3.764 | 6.264 | 0.01002246 |
| 2 | 17.82 | not given | not given | 9.552 | 6.843 | 2.5 | 7.528 | 0.01004303 |
| 3 | 48.9 | 2.2 | 3.7 | 14.895 | 1.5 | 7.591 | 2.437 | 0.01008368 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.28 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 23.1954 | 5.2 | 1.60311 / 60.7 | element 2 |
| 3 | -104.9168 | 0.15 | air |  |
| 4 | 18.4142 | 3.75 | 1.60311 / 60.7 | element 3 |
| 5 | 58.6398 | d5 | air |  |
| 6 | 60.7724 | 1.1026 | 1.6968 / 55.52 | element 4 |
| 7 | 6.6301 | 2 | air |  |
| 8 | -9.8199 | 1 | 1.6968 / 55.52 | element 5 |
| 9 | 11.1626 | 2.4 | 1.80518 / 25.43 | element 6 |
| 10 | -73.944 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 8.957 | 4.2 | 1.6968 / 55.52 | element 7 |
| 13 | -97.9282 | 0.899 | air |  |
| 14 | -18.4246 | 1.2 | 1.80518 / 25.43 | element 8 |
| 15 | 9.9456 | 0.5 | air |  |
| 16 | 16.4456 | 2.4 | 1.6968 / 55.52 | element 9 |
| 17 | -31.7035 | d17 | air |  |
| 18 | 9.9286 | 4.1 | 1.56384 / 60.69 | element 10, asphere |
| 19 | -29.2366 | d19 | air |  |
| 20 | infinity | 5.1 | 1.54771 / 62.83 | filter or cover plate |
| 21 | infinity | 1.21 | air |  |
| 22 | infinity | 0.6 | 1.48749 / 70.2 | filter or cover plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 18 | 0 | -2.2999E-04 | -9.77968E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 17.82 | mm | 0.0713 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 3 is printed -1.04.9168. It is read as -104.9168, and all three focal
  lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
