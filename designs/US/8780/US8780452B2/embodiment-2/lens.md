# Zoom lens, 9 elements, 4.91 to 33.47 mm, f/3.4 to 5.99

- lens: US8780452B2/embodiment-2
- source: US8780452B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.91 to 33.47
- f_number: 3.4 to 5.99
- half_field_deg: 40.5 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 9 elements
and 5 aspheric surfaces. The focal length is 4.91 to 33.47 mm at f/3.4 to 5.99. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.91 | 3.4 | 40.5 | 0.35 | 9.339 | 5.15 | 3.432 |
| 2 | 12.8 | 4.91 | 16.3 | 6.966 | 4.327 | 11.982 | 2.207 |
| 3 | 33.47 | 5.99 | 6.3 | 14.8 | 0.82 | 15.978 | 2.482 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.805 | 0.6 | 1.9229 / 20.8 | element 1 |
| 2 | 17.942 | 2.3 | 1.729 / 54 | element 2 |
| 3 | -92.905 | d3 | air | asphere |
| 4 | 95 | 0.3 | 1.882 / 37.2 | element 3, asphere |
| 5 | 5.386 | 2.14 | air | asphere |
| 6 | -10.748 | 0.4 | 1.6968 / 55.4 | element 4 |
| 7 | 20.328 | 0.2 | air |  |
| 8 | 12.057 | 1.1 | 1.9459 / 17.9 | element 5 |
| 9 | -761.091 | d9 | air |  |
| 10 | infinity | -0.42 | air | stop |
| 11 | 4.001 | 1.6 | 1.8344 / 37.2 | element 6, asphere |
| 12 | 20.144 | 0.85 | 1.9229 / 20.8 | element 7 |
| 13 | 3.897 | 0.25 | air |  |
| 14 | 7.929 | 1 | 1.5831 / 59.4 | element 8 |
| 15 | -13.795 | d15 | air | asphere |
| 16 | 15.108 | 1.3 | 1.5311 / 56 | element 9 |
| 17 | -164.904 | d17 | air |  |
| 18 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.0012E-05 | -1.2376E-08 | 0 | 0 |
| 4 | 0 | -4.4657E-04 | 6.433E-05 | -2.9023E-06 | 4.3012E-08 |
| 5 | 0 | -4.5914E-04 | 6.4576E-05 | 2.3096E-06 | -1.412E-07 |
| 11 | -0.5502 | 4.5447E-04 | 4.0558E-05 | 6.6794E-07 | 4.8575E-07 |
| 15 | 0 | 1.8041E-03 | 6.3816E-05 | 5.1911E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.91 | mm | 0.0196 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.8 | mm | 0.0512 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 33.47 | mm | 0.134 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
