# Zoom lens, 15 elements, 1 to 8.744 mm, f/1.85 to 3.49

- lens: US8040614B2/embodiment-1
- source: US8040614B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 8.744
- f_number: 1.85 to 3.49
- half_field_deg: 38.04 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 15
elements and 11 aspheric surfaces. The focal length is 1 to 8.744 mm at f/1.85 to 3.49, with a half
field of 38.04 to 4.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d15 | d21 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 38.044 | 0.158 | 4.273 | 1.418 | 0.28 | 0.6843 |
| 2 | 2.958 | 2.797 | 13.097 | 2.397 | 2.034 | 0.596 | 1.101 | 0.6868 |
| 3 | 8.744 | 3.49 | 4.392 | 4.117 | 0.315 | 1.352 | 0.345 | 0.6853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.068 | 0.226 | 1.911 / 35.3 | element 1 |
| 2 | 8.4 | 0.023 | 1.534 / 41.7 | element 2 |
| 3 | 9.422 | 0.63 | air | asphere |
| 4 | -18.13 | 0.342 | 1.652 / 58.4 | element 3 |
| 5 | -13.618 | 0.034 | air |  |
| 6 | -66.829 | 0.213 | 1.946 / 18 | element 4 |
| 7 | 11.207 | 0.703 | 1.835 / 42.7 | element 5 |
| 8 | -11.782 | 0.034 | air |  |
| 9 | 5.85 | 0.711 | 1.883 / 40.8 | element 6 |
| 10 | -34.273 | d10 | air |  |
| 11 | -22.634 | 0.158 | 1.851 / 40.1 | element 7, asphere |
| 12 | 1.781 | 0.472 | air | asphere |
| 13 | -2.87 | 0.113 | 1.729 / 54.7 | element 8 |
| 14 | 3.337 | 0.332 | 2.002 / 19.3 | element 9 |
| 15 | -22.634 | d15 | air | asphere |
| 16 | infinity | 0.358 | air | stop |
| 17 | 2.57 | 0.592 | 1.851 / 40.1 | element 10, asphere |
| 18 | -5.253 | 0.23 | air | asphere |
| 19 | 23.989 | 0.342 | 1.487 / 70.5 | element 11 |
| 20 | -4.749 | 0.113 | 2.001 / 25.5 | element 12 |
| 21 | 2.925 | d21 | air |  |
| 22 | 3.233 | 0.512 | 1.553 / 71.7 | element 13, asphere |
| 23 | -3.908 | d23 | air | asphere |
| 24 | -22.634 | 0.158 | 1.689 / 31.2 | element 14, asphere |
| 25 | 3.166 | 0.63 | air | asphere |
| 26 | 3.48 | 0.573 | 1.553 / 71.7 | element 15 |
| 27 | -2.981 | 0.837 | air | asphere |
| 28 | infinity | 0.383 | 1.517 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.015E-03 | 1.049E-05 | -8.895E-07 | 2.578E-07 |
| 11 | 0 | -5.189E-03 | -8.656E-03 | 3.275E-03 | 0 |
| 12 | 0 | -1.253E-03 | -1.662E-02 | 3.966E-03 | -5.395E-03 |
| 15 | 0 | -8.694E-03 | 3.776E-03 | -6.014E-03 | 5.15E-03 |
| 17 | 0 | -1.007E-02 | 2.514E-04 | 5.201E-04 | -1.011E-03 |
| 18 | 0 | 4.24E-03 | 2.807E-03 | -1.933E-03 | -1.387E-04 |
| 22 | 0 | -1.667E-02 | 2.158E-03 | -1.79E-03 | 1.003E-03 |
| 23 | 0 | -3.251E-03 | -1.023E-03 | -2.629E-03 | 2.566E-03 |
| 24 | 0 | -2.04E-02 | 2.849E-02 | -2.646E-02 | 1.096E-02 |
| 25 | 0 | -2.822E-02 | 3.626E-02 | -2.788E-02 | 8.98E-03 |
| 27 | 0 | 3.597E-02 | -9.204E-03 | 2.958E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 2.958 | mm | 0.0118 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 8.744 | mm | 0.035 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08040614-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
