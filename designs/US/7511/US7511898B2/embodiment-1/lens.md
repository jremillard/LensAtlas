# Zoom lens, 12 elements, 1 mm, f/3.3

- lens: US7511898B2/embodiment-1
- source: US7511898B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.3
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 12 elements
and 6 aspheric surfaces. The focal length is 1 mm at f/3.3, with a half field of 32.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.044 | 0.13 | 1.92286 / 20.9 | element 1 |
| 2 | 2.17 | 0.483 | air |  |
| 3 | infinity | 1.531 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.033 | air |  |
| 5 | 3.433 | 0.371 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -8.825 | 0.033 | air | asphere |
| 7 | 3.328 | 0.308 | 1.497 / 81.6 | element 3 |
| 8 | -10.487 | 0.09 | air |  |
| 9 | 1400.33 | 0.072 | 1.90366 / 31.3 | element 4 |
| 10 | 1.23 | 0.193 | air |  |
| 11 | -4.156 | 0.067 | 1.72916 / 54.7 | element 5 |
| 12 | 0.984 | 0.203 | 1.92286 / 20.9 | element 6 |
| 13 | -4.105 | 0.072 | air |  |
| 14 | -1.72 | 0.072 | 1.84666 / 23.8 | element 7 |
| 15 | 7.6 | 1.52 | air |  |
| 16 | 2.447 | 0.215 | 1.58313 / 59.5 | element 8, asphere |
| 17 | -12.001 | 0.033 | air | asphere |
| 18 | infinity | 2.15 | air | stop |
| 19 | 1.903 | 0.371 | 1.58313 / 59.5 | element 9, asphere |
| 20 | -0.917 | 0.072 | 1.8061 / 33.3 | element 10 |
| 21 | -1.556 | 0.93 | air |  |
| 22 | -6.974 | 0.072 | 2.0006 / 25.5 | element 11 |
| 23 | 1.51 | 0.27 | air |  |
| 24 | 1.553 | 0.32 | 1.48749 / 70.4 | element 12, asphere |
| 25 | -6.856 | 0.499 | air |  |
| 26 | infinity | 0.05 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.391 | air |  |
| 28 | infinity | 0.083 | 1.55671 / 58.6 |  |
| 29 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.3404E-02 | 9.5079E-03 | -9.085E-03 | 3.3926E-03 |
| 6 | 0 | -1.1616E-02 | 1.0392E-02 | -9.5378E-03 | 3.5297E-03 |
| 16 | 0 | 5.7415E-02 | 1.0849E-01 | 1.4397E-01 | 1.9766E-01 |
| 17 | 0 | 9.3268E-02 | 1.2825E-01 | 1.1681E-01 | 4.0412E-01 |
| 19 | 0 | -5.3911E-02 | 1.1819E-02 | 2.2487E-02 | 1.1698E-02 |
| 24 | 0 | -3.3671E-02 | -2.0362E-02 | 4.514E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07511898-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 16: 1.58313 here, 1.64831 there.
- The patent also prints the spaces of the other zoom positions: d8 = 0.09, 1, 1.52; d15 = 1.52,
  0.61, 0.09; d18 = 2.15, 1.39, 0.37; d21 = 0.93, 1.21, 1.35; d23 = 0.27, 0.74, 1.63.
