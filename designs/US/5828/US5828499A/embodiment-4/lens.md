# Zoom lens, 13 elements, 39.0006 to 154.0379 mm, f/3.91 to 10

- lens: US5828499A/embodiment-4
- source: US5828499A
- example: Fourth Embodiment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.0006 to 154.0379
- f_number: 3.91 to 10
- half_field_deg: 29.22 to 7.785
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 39.0006 to 154.0379 mm at f/3.91 to 10, with a half field of
29.22 to 7.785 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.0006 | 3.91 | 29.22 | 2.1462 | 4.4295 | 3.1455 | 16.8906 | 9.1076 |
| 2 | 75.4128 | 6.23 | 15.445 | 12.6178 | 2.4454 | 5.1296 | 8.9876 | 30.8846 |
| 3 | 154.0379 | 10 | 7.785 | 25.1286 | 1.2625 | 6.3125 | 1.8874 | 70.5056 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.7629 | 4.04 | 1.48749 / 70.41 | element 1 |
| 2 | -41.5931 | 1.389 | 1.86074 / 23.01 | element 2 |
| 3 | -63.8442 | d3 | air |  |
| 4 | -41.0431 | 1.136 | 1.79668 / 45.47 | element 3 |
| 5 | 22.0039 | 0.884 | air |  |
| 6 | 18.9015 | 3.156 | 1.78472 / 25.8 | element 4 |
| 7 | -125.9017 | 1.01 | air |  |
| 8 | -21.0658 | 1.136 | 1.79668 / 45.47 | element 5 |
| 9 | -222.8375 | d9 | air |  |
| 10 | 440.1793 | 2.146 | 1.5168 / 64.1 | element 6 |
| 11 | -20.2109 | d11 | air |  |
| 12 | infinity | 2.273 | air | stop |
| 13 | -44.7139 | 1.263 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -63.0506 | 0.379 | air |  |
| 15 | 28.1801 | 3.409 | 1.48749 / 70.41 | element 8 |
| 16 | -15.0147 | 1.263 | 1.86074 / 23.01 | element 9 |
| 17 | -24.9142 | 2.02 | air |  |
| 18 | -24.4953 | 1.641 | 1.49108 / 57.57 | element 10 |
| 19 | -20.9632 | d19 | air |  |
| 20 | -63.2488 | 3.156 | 1.80458 / 25.5 | element 11 |
| 21 | -22.5391 | 0.253 | air |  |
| 22 | -53.6956 | 1.263 | 1.79668 / 45.47 | element 12 |
| 23 | -215.4205 | 4.293 | air |  |
| 24 | -15.1489 | 1.515 | 1.77279 / 49.45 | element 13 |
| 25 | -832.3912 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.1071E-05 | -4.0225E-08 | -1.6187E-09 | 9.7541E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0006 | mm | 0.156 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.1076 | mm | 0.2340036 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 75.4128 | mm | 0.302 | printed | Fourth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.8846 | mm | 0.4524768 | printed | Fourth Embodiment in text.md |
| f_3 | focal length | position 3 | 154.0379 | mm | 0.616 | printed | Fourth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 70.5056 | mm | 0.9242274 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
