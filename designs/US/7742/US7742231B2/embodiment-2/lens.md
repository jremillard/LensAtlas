# Zoom lens, 10 elements, 1 to 2.83 mm, f/3.77 to 4.6

- lens: US7742231B2/embodiment-2
- source: US7742231B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.83
- f_number: 3.77 to 4.6
- half_field_deg: 28.88 to 10.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 10
elements and 5 aspheric surfaces. The focal length is 1 to 2.83 mm at f/3.77 to 4.6, with a half
field of 28.88 to 10.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.77 | 28.875 | 0.0767 | 0.879 | 0.9999 | 0.2309 | 0.318524 |
| 2 | 1.68 | 4.04 | 17.11 | 0.5401 | 0.4156 | 0.6574 | 0.5734 | 0.318545 |
| 3 | 2.83 | 4.6 | 10.285 | 0.8798 | 0.076 | 0.3029 | 0.9279 | 0.318895 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.2491 | 0.092 | 1.92286 / 20.88 | element 1 |
| 2 | 1.2595 | 0.205 | air |  |
| 3 | infinity | 1.026 | 1.83481 / 42.72 |  |
| 4 | infinity | 0.044 | air |  |
| 5 | 1.8659 | 0.323 | 1.76802 / 49.23 | element 2, asphere |
| 6 | -2.3926 | d6 | air | asphere |
| 7 | 26.5389 | 0.073 | 1.883 / 40.8 | element 3 |
| 8 | 1.0997 | 0.133 | air |  |
| 9 | -1.5542 | 0.066 | 1.8042 / 46.5 | element 4 |
| 10 | 1.1627 | 0.147 | 1.92286 / 20.88 | element 5 |
| 11 | 6.73 | d11 | air |  |
| 12 | 1.8578 | 0.223 | 1.76802 / 49.23 | element 6, asphere |
| 13 | -3.7822 | 0.135 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | 1.6721 | 0.327 | 1.58313 / 59.456 | element 7, asphere |
| 16 | -0.827 | 0.073 | 1.90366 / 31.31 | element 8 |
| 17 | -1.5102 | d17 | air |  |
| 18 | 3.0791 | 0.073 | 1.84666 / 23.78 | element 9 |
| 19 | 0.8358 | 0.271 | air |  |
| 20 | 1.3196 | 0.324 | 1.48749 / 70.44 | element 10 |
| 21 | infinity | 0.95 | air |  |
| 22 | infinity | 0.126 | 1.5168 / 64.19 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.78342E-02 | 9.77047E-02 | -4.46409E-01 | 6.33757E-01 |
| 6 | 0 | 1.16633E-02 | 1.08727E-01 | -5.09389E-01 | 7.58994E-01 |
| 12 | 0 | -1.1012E-04 | -7.4614E-01 | 4.74398E+00 | -1.05679E+01 |
| 13 | 0 | 7.08374E-02 | -7.94034E-01 | 5.05537E+00 | -1.14476E+01 |
| 15 | 0 | -2.74041E-02 | -1.06751E-01 | 1.10198E+00 | -2.367E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.3176 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.68 | mm | 0.00672 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.3176 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 2.83 | mm | 0.0113 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.3176 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
