# Zoom lens, 14 elements, 24.86 to 82 mm, f/3.7 to 4.7

- lens: US6212017B1/embodiment-1
- source: US6212017B1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.86 to 82
- f_number: 3.7 to 4.7
- half_field_deg: 42.2 to 14.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Soft focus lens systems". It has
14 elements and 2 aspheric surfaces. The focal length is 24.86 to 82 mm at f/3.7 to 4.7, with a half
field of 42.2 to 14.3 degrees. The table gives 3 positions.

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
| 1 | 24.86 | 3.7 | 42.2 | 2.49 | 17.11 | 6.72 | 38.5 |
| 2 | 45.01 | 4 | 25.3 | 10.7 | 8.11 | 2.96 | 55.16 |
| 3 | 82 | 4.7 | 14.3 | 25.3 | 3.04 | 1 | 71.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31783.807 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 123.864 | 5.6 | 1.6968 / 55.5 | element 2 |
| 3 | -240.094 | 0.1 | air |  |
| 4 | 53.214 | 5 | 1.6968 / 55.5 | element 3 |
| 5 | 166.181 | d5 | air |  |
| 6 | 118.092 | 1.1 | 1.804 / 46.6 | element 4 |
| 7 | 16.017 | 4.71 | air |  |
| 8 | -69.92 | 3.6 | 1.72825 / 28.5 | element 5 |
| 9 | -17.754 | 1.2 | 1.804 / 46.6 | element 6 |
| 10 | 44.049 | 0.1 | air |  |
| 11 | 29.045 | 2.6 | 1.84666 / 23.8 | element 7 |
| 12 | 84.385 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 32.014 | 3.2 | 1.58913 / 61.2 | element 8, asphere |
| 15 | 813.795 | 0.1 | air |  |
| 16 | 28.365 | 3.4 | 1.51633 / 64.1 | element 9 |
| 17 | -183.545 | 1.37 | air |  |
| 18 | -29.178 | 1.1 | 1.62588 / 35.7 | element 10 |
| 19 | -55037.039 | d19 | air |  |
| 20 | 38.529 | 3 | 1.58913 / 61.2 | element 11 |
| 21 | -159.02 | 0.15 | air |  |
| 22 | 30.157 | 4.6 | 1.6968 / 55.5 | element 12 |
| 23 | -40.923 | 0.1 | air |  |
| 24 | -506.806 | 1 | 1.8061 / 33.3 | element 13, asphere |
| 25 | 19.288 | 3.44 | air |  |
| 26 | -49.691 | 2 | 1.801 / 35 | element 14 |
| 27 | -37.872 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | 1.2E-05 |
| 24 | -1 | -4.0066E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.86 | mm | 0.0994 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.5 | mm | 0.14916 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 45.01 | mm | 0.18 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 55.16 | mm | 0.27006 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.25 | mm | 0.492 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A soft focus lens: it has strong spherical aberration on purpose. The patent prints it as SAU =
  -3.7 mm at the short end, and the table gives -3.61 mm at the edge of the aperture.
- The table prints the diaphragm without a surface number. Here it is surface 13, so the numbers
  behind it are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
