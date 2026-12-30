# Zoom lens, 9 elements, 25.5 to 49 mm, f/3.56 to 4.99

- lens: US5715097A/embodiment-8
- source: US5715097A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 49
- f_number: 3.56 to 4.99
- half_field_deg: 41.385 to 23.795
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 25.5 to 49 mm at f/3.56 to 4.99, with a half field of 41.385 to 23.795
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

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.56 | 41.385 | 22.06006 | 3.47634 | 0.76684 | 40.3098 |
| 2 | 35 | 4.13 | 31.915 | 10.1608 | 3.47634 | 11.09205 | 40.3098 |
| 3 | 49 | 4.99 | 23.795 | 1.03502 | 3.47634 | 26.30822 | 40.3098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.583 | 3 | 1.61272 / 58.5 | element 1 |
| 2 | 14.7276 | 5.9347 | air | asphere |
| 3 | 34.3336 | 2.3751 | 1.79668 / 45.4 | element 2 |
| 4 | 21.7024 | 4.5 | air |  |
| 5 | 22.1499 | 4 | 1.73037 / 25.5 | element 3 |
| 6 | 37.9191 | d6 | air |  |
| 7 | 111.6346 | 1.6 | 1.49782 / 82.5 | element 4 |
| 8 | -41.5154 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 22.273 | 5 | 1.56013 / 47 | element 5 |
| 11 | -58.8093 | 0.9428 | air |  |
| 12 | -28.2525 | 7.5428 | 1.68893 / 31.1 | element 6 |
| 13 | 26.0002 | 1.8333 | air |  |
| 14 | -59.9522 | 2.8452 | 1.59318 / 67.9 | element 7 |
| 15 | -18.8095 | 1.5 | air |  |
| 16 | -111.5881 | 2.1302 | 1.49782 / 82.5 | element 8 |
| 17 | -43.4325 | d17 | air |  |
| 18 | 222.5824 | 2 | 1.5168 / 64.1 | element 9 |
| 19 | 1600.8694 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.417 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.3098 | mm | 0.153 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.3098 | mm | 0.21 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 40.3098 | mm | 0.294 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The column of the thicknesses is shifted by one line from surface 10 on: the table prints 0.1000,
  5.0000, 0.9428, 7.5428, 1.8333, 2.8452 and 1.5000 for surfaces 10 to 16. 0.1000 is the space
  behind the stop printed twice, and the thickness of the last lens of the group (surface 16) is
  lost. With the column moved back and 2.1302, the thickness of this lens in embodiment 6, the three
  focal lengths and the three image distances come out as printed (a fit gives 2.11).
- The table was read by an AI from the text of the patent and traced before it was taken.
