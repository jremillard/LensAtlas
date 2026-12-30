# Zoom lens, 14 elements, 28.91 to 82 mm, f/3.2 to 4.7

- lens: US6212017B1/embodiment-3
- source: US6212017B1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.91 to 82
- f_number: 3.2 to 4.7
- half_field_deg: 38.1 to 14.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Soft focus lens systems". It has
14 elements and 1 aspheric surface. The focal length is 28.91 to 82 mm at f/3.2 to 4.7, with a half
field of 38.1 to 14.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 28.91 | 3.2 | 38.1 | 3 | 13.61 | 5.57 | 41.52 |
| 2 | 45 | 3.8 | 25.2 | 13.06 | 8.1 | 3.21 | 52.15 |
| 3 | 82 | 4.7 | 14.3 | 27.15 | 2.83 | 1.01 | 68.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1519.075 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 124.575 | 5.6 | 1.6968 / 55.5 | element 2 |
| 3 | -202.759 | 0.1 | air |  |
| 4 | 51.063 | 5 | 1.6968 / 55.5 | element 3 |
| 5 | 109.17 | d5 | air |  |
| 6 | 123.289 | 1.1 | 1.804 / 46.6 | element 4 |
| 7 | 16.564 | 4.6 | air |  |
| 8 | -61.473 | 3.6 | 1.72825 / 28.5 | element 5 |
| 9 | -17.635 | 1.2 | 1.804 / 46.6 | element 6 |
| 10 | 48.33 | 0.1 | air |  |
| 11 | 30.183 | 2.6 | 1.84666 / 23.8 | element 7 |
| 12 | 85.318 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 24.716 | 3.2 | 1.58913 / 61.2 | element 8 |
| 15 | 71.151 | 0.1 | air |  |
| 16 | 33.928 | 3.4 | 1.51633 / 64.1 | element 9 |
| 17 | -73.522 | 0.9 | air |  |
| 18 | -31.236 | 1.1 | 1.62588 / 35.7 | element 10 |
| 19 | 5065.591 | d19 | air |  |
| 20 | 48.466 | 3.62 | 1.58913 / 61.2 | element 11 |
| 21 | -45.084 | 0.15 | air |  |
| 22 | 31.837 | 4.6 | 1.6968 / 55.5 | element 12 |
| 23 | -49.353 | 0.1 | air |  |
| 24 | -229.852 | 1 | 1.8061 / 33.3 | element 13, asphere |
| 25 | 20.292 | 4.54 | air |  |
| 26 | -21.624 | 2 | 1.801 / 35 | element 14 |
| 27 | -20.849 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 24 | -1 | -3.5072E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.91 | mm | 0.116 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.52 | mm | 0.17346 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.15 | mm | 0.27 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.44 | mm | 0.492 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A soft focus lens: it has strong spherical aberration on purpose. The patent prints it as SAU =
  -6.56 mm at the short end, and the table gives -6.63 mm at the edge of the aperture.
- The table prints the diaphragm without a surface number. Here it is surface 13, so the numbers
  behind it are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
