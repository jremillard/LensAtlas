# Zoom lens, 8 elements, 25.5 to 48.8 mm, f/4.06 to 5.61

- lens: US5715097A/embodiment-1
- source: US5715097A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 48.8
- f_number: 4.06 to 5.61
- half_field_deg: 41.175 to 23.905
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and 1 aspheric
surface. The focal length is 25.5 to 48.8 mm at f/4.06 to 5.61, with a half field of 41.175 to
23.905 degrees. The table gives 3 positions.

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
| 1 | 25.5 | 4.06 | 41.175 | 24.20021 | 3.35776 | 46.65558 |
| 2 | 35 | 4.69 | 31.91 | 10.94129 | 3.35776 | 56.04545 |
| 3 | 48.8 | 5.61 | 23.905 | 0.87697 | 3.35776 | 69.68549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.9735 | 2.6507 | 1.6968 / 55.6 | element 1 |
| 2 | 15.0529 | 5.85 | air | asphere |
| 3 | 41.9348 | 2.3412 | 1.79668 / 45.4 | element 2 |
| 4 | 26.3468 | 4.4493 | air |  |
| 5 | 24.9776 | 4.0233 | 1.73037 / 25.5 | element 3 |
| 6 | 50.5858 | d6 | air |  |
| 7 | 131.4301 | 2.1985 | 1.49782 / 82.5 | element 4 |
| 8 | -42.6883 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 19.3105 | 4.0693 | 1.54813 / 45.9 | element 5 |
| 11 | -56.2649 | 0.9 | air |  |
| 12 | -27.209 | 7.2 | 1.75692 / 31.6 | element 6 |
| 13 | 25.3419 | 1.75 | air |  |
| 14 | -62.4093 | 2.7159 | 1.59318 / 67.9 | element 7 |
| 15 | -18.0725 | 0.7 | air |  |
| 16 | -49.1938 | 2.0333 | 1.49782 / 82.5 | element 8 |
| 17 | -26.6507 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4557 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 46.65558 | mm | 0.153 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 56.04545 | mm | 0.21 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 69.68549 | mm | 0.2928 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
