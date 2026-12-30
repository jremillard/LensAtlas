# Zoom lens, 8 elements, 25.5 to 48.8 mm, f/4.06 to 5.6

- lens: US5715097A/embodiment-2
- source: US5715097A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 48.8
- f_number: 4.06 to 5.6
- half_field_deg: 41.205 to 23.83
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 25.5 to 48.8 mm at f/4.06 to 5.6, with a half field of 41.205 to 23.83
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by κ = 1 + K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 25.5 | 4.06 | 41.205 | 24.08972 | 3.35689 | 45.70261 |
| 2 | 35 | 4.69 | 31.83 | 10.8308 | 3.35689 | 55.09248 |
| 3 | 48.8 | 5.6 | 23.83 | 0.76648 | 3.35689 | 68.73252 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.0328 | 2.6507 | 1.6935 / 53.8 | element 1 |
| 2 | 15.2512 | 5.85 | air | asphere |
| 3 | 39.9917 | 2.3412 | 1.79668 / 45.4 | element 2 |
| 4 | 25.5024 | 4.4493 | air |  |
| 5 | 25.1339 | 4.0233 | 1.73037 / 25.5 | element 3 |
| 6 | 51.1596 | d6 | air |  |
| 7 | 222.6881 | 2.1985 | 1.49782 / 82.5 | element 4 |
| 8 | -37.7354 | d8 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 19.7647 | 5 | 1.54813 / 45.9 | element 5 |
| 11 | -44.7509 | 0.9 | air |  |
| 12 | -26.307 | 7.2 | 1.75692 / 31.6 | element 6 |
| 13 | 24.8929 | 1.75 | air |  |
| 14 | -61.2128 | 2.7159 | 1.59318 / 67.9 | element 7 |
| 15 | -21.3699 | 0.7 | air |  |
| 16 | -42.1064 | 2.0333 | 1.49782 / 82.5 | element 8 |
| 17 | -19.9963 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4557 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |
| 8 | -0.8067 | -7.475E-17 | 9.1543E-09 | -5.2379E-16 | -2.2654E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 45.70261 | mm | 0.153 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 55.09248 | mm | 0.21 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.73252 | mm | 0.2928 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
