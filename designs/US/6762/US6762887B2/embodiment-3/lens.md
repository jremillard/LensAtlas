# Zoom lens, 7 elements, 3.05 to 7.9 mm, f/1.02 to 1.76

- lens: US6762887B2/embodiment-3
- source: US6762887B2
- example: Table 7, Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.05 to 7.9
- f_number: 1.02 to 1.76
- half_field_deg: 59.05 to 21.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 7
elements and 3 aspheric surfaces. The focal length is 3.05 to 7.9 mm at f/1.02 to 1.76, with a half
field of 59.05 to 21.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.05 | 1.02 | 59.05 | 10.103 | 7.7 | 1 | 4.227183 |
| 2 | 5.33 | 1.36 | 32.5 | 2.587 | 4.387 | 4.313 | 4.2284 |
| 3 | 7.9 | 1.76 | 21.8 | 1.62 | 0.651 | 8.049 | 4.228552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.753 | 0.87 | 1.83932 / 36.9 | element 1 |
| 2 | 5.946 | 4.12 | air |  |
| 3 | -15.309 | 0.9 | 1.74678 / 49.1 | element 2 |
| 4 | 15.308 | 0.91 | air |  |
| 5 | 15.702 | 3.01 | 1.85504 / 23.6 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 11.999 | 4.85 | 1.73234 / 54.4 | element 4 |
| 9 | infinity | 0.43 | air | asphere |
| 10 | 12.332 | 2.6 | 1.57486 / 57.5 | element 5, asphere |
| 11 | -32.74 | 0.15 | air | asphere |
| 12 | -40.208 | 0.81 | 1.85504 / 23.6 | element 6 |
| 13 | 9.401 | 0.54 | air |  |
| 14 | 13.259 | 3.96 | 1.71615 / 53.6 | element 7 |
| 15 | -13.259 | d15 | air |  |
| 16 | infinity | 5 | 1.51825 / 63.9 | plane plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.595589E-05 | -1.817728E-08 | 1.016315E-08 | 4.301033E-12 |
| 10 | 1.3710183 | -3.744645E-04 | 5.078833E-06 | -4.936176E-07 | 5.136866E-09 |
| 11 | -123.0703588 | -3.960936E-05 | 7.247353E-06 | -4.811472E-07 | 5.67636E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.05 | mm | 0.0122 | printed | Table 7, Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 5.33 | mm | 0.0213 | printed | Table 7, Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 7.9 | mm | 0.0316 | printed | Table 7, Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space after surface 15 is printed as 1.00 only, for the wide-angle end. The stop, the plane
  plate and the image stand still and only the lens groups move, so this space grows by as much as
  the space after surface 7 shrinks: 4.313 and 8.049 at the other positions. With these values the
  image stays at one place within 0.002 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
