# Zoom lens, 9 elements, 25.5 to 49 mm, f/4.11 to 5.59

- lens: US5715097A/embodiment-6
- source: US5715097A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 49
- f_number: 4.11 to 5.59
- half_field_deg: 41.505 to 23.775
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 25.5 to 49 mm at f/4.11 to 5.59, with a half field of 41.505 to 23.775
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
| 1 | 25.5 | 4.11 | 41.505 | 25.1878 | 3.20606 | 0.7517 | 43.15633 |
| 2 | 35 | 4.7 | 31.945 | 11.34141 | 3.20606 | 8.80504 | 43.15633 |
| 3 | 49 | 5.59 | 23.775 | 0.72238 | 3.20606 | 20.67313 | 43.15633 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.0409 | 2.6891 | 1.6968 / 55.6 | element 1 |
| 2 | 15.6891 | 5.9348 | air | asphere |
| 3 | 41.4498 | 2.3751 | 1.79631 / 40.9 | element 2 |
| 4 | 23.3644 | 4.5138 | air |  |
| 5 | 23.7576 | 4.0816 | 1.73037 / 25.5 | element 3 |
| 6 | 48.8286 | d6 | air |  |
| 7 | 130.1185 | 1.8 | 1.49782 / 82.5 | element 4 |
| 8 | -41.9974 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 19.6744 | 5 | 1.54813 / 45.9 | element 5 |
| 11 | -55.3931 | 0.9429 | air |  |
| 12 | -26.9934 | 7.5429 | 1.75692 / 31.6 | element 6 |
| 13 | 25.3973 | 1.8333 | air |  |
| 14 | -83.9032 | 2.8452 | 1.59318 / 67.9 | element 7 |
| 15 | -17.8349 | 0.7333 | air |  |
| 16 | -202.1955 | 2.1302 | 1.49782 / 82.5 | element 8 |
| 17 | -45.8117 | d17 | air |  |
| 18 | -60.1374 | 2 | 1.5168 / 64.1 | element 9 |
| 19 | -85.7705 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.417 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 43.15633 | mm | 0.153 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.15633 | mm | 0.21 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.15633 | mm | 0.294 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
